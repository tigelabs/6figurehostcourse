// Runs the site on Node.js (Hostinger) the same way Cloudflare Pages ran it:
// - files in public/ are served with Pages' rules (clean URLs, _redirects, _headers, 404.html)
// - files in functions/ answer requests exactly like Pages Functions (same code, unchanged)
// - functions/_middleware.js runs first for every request
// - env.CODES (the Cloudflare KV store) is replaced by a MySQL table, see kv.mjs
import http from 'node:http';
import fs from 'node:fs';
import fsp from 'node:fs/promises';
import path from 'node:path';
import { Readable } from 'node:stream';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createKV, ensureGeneratedKeys } from './kv.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
function read(f) { try { return fs.readFileSync(f, 'utf8'); } catch { return ''; } }
const PUBLIC = path.join(ROOT, 'public');
const FUNCS = path.join(ROOT, 'functions');
loadDotEnv(path.join(ROOT, '.env'));

// Public settings (prices, URLs) live in defaults.json; Hostinger's environment variables override them.
// Private keys (Stripe, Brevo, session, admin) are only set in Hostinger's environment variables.
const defaults = JSON.parse(read(path.join(ROOT, 'server/defaults.json')) || '{}');
const env = { ...defaults, ...process.env };
env.CODES = await createKV(env);
await ensureGeneratedKeys(env, ['SESSION_SECRET', 'ADMIN_KEY']);

// Access codes made by hand (server/seed-codes.json): created on start if they don't exist yet.
// Existing codes are never changed, so a code's devices and progress stay as they are.
try {
  const seeds = JSON.parse(read(path.join(ROOT, 'server/seed-codes.json')) || '[]');
  for (const s of seeds) {
    if (!s || !s.code || (await env.CODES.get('code:' + s.code))) continue;
    await env.CODES.put('code:' + s.code, JSON.stringify({ code: s.code, email: s.email || '', name: s.name || '', orderId: '', active: true, devices: [], createdAt: new Date().toISOString(), source: 'seed', products: s.products || ['course'] }));
    if (s.email) await env.CODES.put('email:' + s.email.toLowerCase(), s.code);
  }
} catch (e) { console.error('seed codes:', e.message); }

// ---------- Pages Functions routing ----------
const routes = [];   // { re, keys, mod, depth }
let middleware = null;
async function loadFunctions(dir, prefix = '') {
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, ent.name);
    if (ent.isDirectory()) { await loadFunctions(full, prefix + '/' + ent.name); continue; }
    if (!/\.(m?js)$/.test(ent.name)) continue;
    const mod = await import(pathToFileURL(full).href);
    const base = ent.name.replace(/\.m?js$/, '');
    if (base === '_middleware') { if (!prefix) middleware = mod; continue; }
    const segs = (prefix + '/' + (base === 'index' ? '' : base)).split('/').filter(Boolean);
    const keys = [];
    const re = new RegExp('^/' + segs.map((s) => {
      const m = s.match(/^\[(\.\.\.)?(\w+)\]$/);
      if (!m) return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      keys.push({ name: m[2], rest: !!m[1] });
      return m[1] ? '(.+)' : '([^/]+)';
    }).join('/') + '/?$');
    routes.push({ re, keys, mod, dynamic: keys.length });
  }
}
await loadFunctions(FUNCS);
routes.sort((a, b) => a.dynamic - b.dynamic);

function handlerFor(mod, method) {
  const m = method.charAt(0) + method.slice(1).toLowerCase();
  return mod['onRequest' + m] || mod.onRequest || null;
}

// ---------- static files (Pages rules) ----------
const MIME = {
  html: 'text/html; charset=utf-8', css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8', mjs: 'text/javascript; charset=utf-8',
  json: 'application/json; charset=utf-8', txt: 'text/plain; charset=utf-8', xml: 'application/xml; charset=utf-8', svg: 'image/svg+xml',
  png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', gif: 'image/gif', webp: 'image/webp', avif: 'image/avif', ico: 'image/x-icon',
  mp4: 'video/mp4', webm: 'video/webm', mp3: 'audio/mpeg', pdf: 'application/pdf', zip: 'application/zip',
  woff: 'font/woff', woff2: 'font/woff2', ttf: 'font/ttf', otf: 'font/otf', webmanifest: 'application/manifest+json',
  doc: 'application/msword', docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  xls: 'application/vnd.ms-excel', xlsx: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
};
const redirects = parseRedirects(read(path.join(PUBLIC, '_redirects')));
const headerRules = parseHeaders(read(path.join(PUBLIC, '_headers')));

function isFile(f) { try { return fs.statSync(f).isFile(); } catch { return false; } }
function safeJoin(p) {
  const f = path.join(PUBLIC, p);
  return f.startsWith(PUBLIC + path.sep) || f === PUBLIC ? f : null;
}
function parseRedirects(txt) {
  return txt.split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#')).map((l) => {
    const [from, to, status] = l.split(/\s+/);
    return { from, to, status: Number(status) || 302 };
  });
}
function parseHeaders(txt) {
  const rules = []; let cur = null;
  for (const line of txt.split('\n')) {
    if (!line.trim() || line.trim().startsWith('#')) continue;
    if (!/^\s/.test(line)) { cur = { pattern: line.trim(), headers: [] }; rules.push(cur); continue; }
    const i = line.indexOf(':'); if (cur && i > 0) cur.headers.push([line.slice(0, i).trim(), line.slice(i + 1).trim()]);
  }
  return rules.map((r) => ({ ...r, re: new RegExp('^' + r.pattern.replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*') + '$') }));
}

async function serveStatic(request) {
  const url = new URL(request.url);
  let p;
  try { p = decodeURIComponent(url.pathname); } catch { return notFound(); }
  for (const r of redirects) {
    if (r.from === p) return new Response(null, { status: r.status, headers: { Location: new URL(r.to, url).toString() } });
  }
  if (p.includes('\0') || p.split('/').includes('..')) return notFound();
  const redirect = (to) => new Response(null, { status: 308, headers: { Location: to + url.search } });

  if (p.endsWith('/index.html') && isFile(safeJoin(p))) return redirect(p.slice(0, -'index.html'.length));
  if (p.endsWith('.html') && isFile(safeJoin(p))) return redirect(p.slice(0, -5));

  let file = null;
  if (p.endsWith('/')) { const f = safeJoin(p + 'index.html'); if (f && isFile(f)) file = f; }
  else {
    const exact = safeJoin(p);
    if (exact && isFile(exact) && !p.endsWith('/_redirects') && !p.endsWith('/_headers')) file = exact;
    else if (isFile(safeJoin(p + '.html'))) file = safeJoin(p + '.html');
    else if (isFile(safeJoin(p + '/index.html'))) return redirect(p + '/');
  }
  if (!file) return notFound();
  return fileResponse(file, request, p, 200);
}

async function notFound() {
  const f = path.join(PUBLIC, '404.html');
  if (isFile(f)) return fileResponse(f, null, '/404.html', 404);
  return new Response('Not found', { status: 404 });
}

async function fileResponse(file, request, urlPath, status) {
  const st = await fsp.stat(file);
  const ext = path.extname(file).slice(1).toLowerCase();
  const headers = new Headers({ 'Content-Type': MIME[ext] || 'application/octet-stream', 'Accept-Ranges': 'bytes' });
  const etag = `"${st.size.toString(16)}-${Math.floor(st.mtimeMs).toString(16)}"`;
  headers.set('ETag', etag);
  // Pictures, videos and fonts rarely change (a changed file gets a new name or ?v=): keep them a week in the
  // browser and Hostinger's CDN, so visitors don't wait for the server. HTML is always checked; CSS/JS for 4 hours.
  const MEDIA = /^(jpe?g|png|webp|avif|gif|svg|ico|mp4|webm|mov|woff2?|ttf|otf)$/;
  if (!headers.has('Cache-Control')) headers.set('Cache-Control', ext === 'html' ? 'public, max-age=0, must-revalidate'
    : MEDIA.test(ext) ? 'public, max-age=604800, stale-while-revalidate=2592000' : 'public, max-age=14400, must-revalidate');
  for (const r of headerRules) if (r.re.test(urlPath)) for (const [k, v] of r.headers) headers.set(k, v);
  if (request && status === 200) {
    if (request.headers.get('if-none-match') === etag) return new Response(null, { status: 304, headers });
    const range = request.headers.get('range');
    const m = range && range.match(/^bytes=(\d*)-(\d*)$/);
    if (m && (m[1] || m[2])) {
      let start = m[1] ? Number(m[1]) : st.size - Number(m[2]);
      let end = m[1] && m[2] ? Number(m[2]) : st.size - 1;
      if (start < 0) start = 0;
      if (start >= st.size || end < start) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${st.size}` } });
      end = Math.min(end, st.size - 1);
      headers.set('Content-Range', `bytes ${start}-${end}/${st.size}`);
      headers.set('Content-Length', String(end - start + 1));
      return new Response(request.method === 'HEAD' ? null : Readable.toWeb(fs.createReadStream(file, { start, end })), { status: 206, headers });
    }
  }
  headers.set('Content-Length', String(st.size));
  const body = request && request.method === 'HEAD' ? null : Readable.toWeb(fs.createReadStream(file));
  return new Response(body, { status, headers });
}

// ---------- request handling ----------
async function handle(request) {
  const url = new URL(request.url);
  const run = async () => {
    for (const r of routes) {
      const m = url.pathname.match(r.re);
      if (!m) continue;
      const fn = handlerFor(r.mod, request.method);
      if (!fn) break;
      const params = {};
      r.keys.forEach((k, i) => { params[k.name] = k.rest ? m[i + 1].split('/') : decodeURIComponent(m[i + 1]); });
      return fn(ctx(request, params, () => serveStatic(request)));
    }
    return serveStatic(request);
  };
  if (middleware && middleware.onRequest) {
    return middleware.onRequest(ctx(request, {}, async (input, init) => {
      if (input) request = input instanceof Request ? input : new Request(input, init);
      return run();
    }));
  }
  return run();
}

function ctx(request, params, next) {
  return { request, env, params, next, data: {}, waitUntil: (p) => Promise.resolve(p).catch((e) => console.error(e)), passThroughOnException() {} };
}

function toRequest(req) {
  const proto = (req.headers['x-forwarded-proto'] || '').split(',')[0].trim() || (req.socket.encrypted ? 'https' : 'http');
  const host = req.headers['x-forwarded-host'] || req.headers.host || 'localhost';
  const url = new URL(req.url, `${proto === 'http' && !/^localhost|^127\./.test(host) ? 'https' : proto}://${host}`);
  const headers = new Headers();
  for (const [k, v] of Object.entries(req.headers)) {
    if (k === 'cf-connecting-ip' || k.startsWith(':')) continue;
    if (Array.isArray(v)) v.forEach((x) => headers.append(k, x)); else if (v != null) headers.set(k, v);
  }
  // The visitor's IP: the last address added by the proxy in front of the app.
  const xff = String(req.headers['x-forwarded-for'] || '').split(',').map((s) => s.trim()).filter(Boolean);
  headers.set('CF-Connecting-IP', req.headers['x-real-ip'] || xff[xff.length - 1] || req.socket.remoteAddress || '');
  const hasBody = !['GET', 'HEAD'].includes(req.method);
  const request = new Request(url, { method: req.method, headers, body: hasBody ? Readable.toWeb(req) : undefined, duplex: hasBody ? 'half' : undefined });
  Object.defineProperty(request, 'cf', { value: {}, enumerable: false });
  return request;
}

async function send(res, response, method) {
  const headers = {};
  response.headers.forEach((v, k) => { if (k !== 'set-cookie') headers[k] = v; });
  const cookies = response.headers.getSetCookie ? response.headers.getSetCookie() : [];
  if (cookies.length) headers['set-cookie'] = cookies;
  res.writeHead(response.status, headers);
  if (!response.body || method === 'HEAD') { res.end(); return; }
  Readable.fromWeb(response.body).on('error', () => res.destroy()).pipe(res);
}

const server = http.createServer(async (req, res) => {
  try {
    const request = toRequest(req);
    const response = await handle(request);
    await send(res, response, req.method);
  } catch (e) {
    console.error(new Date().toISOString(), req.method, req.url, e);
    if (!res.headersSent) res.writeHead(500, { 'Content-Type': 'text/plain' });
    res.end('Server error');
  }
});
const port = Number(process.env.PORT || 3000);
server.listen(port, () => console.log(`Rental Insiders site on port ${port}`));

function loadDotEnv(file) {
  for (const line of read(file).split('\n')) {
    const m = line.match(/^\s*([A-Z_][A-Z0-9_]*)\s*=\s*(.*)\s*$/);
    if (m && process.env[m[1]] === undefined) process.env[m[1]] = m[2].replace(/^(['"])(.*)\1$/, '$2');
  }
}
