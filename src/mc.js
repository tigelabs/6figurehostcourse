// Free masterclass: personal access windows, checked on the server.
//
// Every viewer has a record in KV (env.CODES) under mcr:<id>:
//   - sign-ups get a personal code (id = the code). Their access runs ACCESS_DAYS from sign-up.
//     The code is saved on the Brevo contact as MC_CODE and arrives in the link /masterclassvideo/?c=CODE.
//   - visitors without a code get an anonymous id (a...). Their access runs ACCESS_DAYS from first open.
// After the access window: a one-time bonus of BONUS_HOURS, starting the first time they open the page after it.
// Then the masterclass is closed.
// Masterclass price: PRICE_DAYS from the first time they open the masterclass (any record).
// The browser remembers which record it uses in a signed cookie (ri_mcid); the checkout reads the same cookie.
import { signValue, readSigned } from './lib.js';

export const ACCESS_DAYS = 5, BONUS_HOURS = 24, PRICE_DAYS = 3;
export const VIDEO_ID = '0Bfym8N8JJA';
export const MC_COOKIE = 'ri_mcid';
const DAY = 864e5, HOUR = 36e5, TTL = 400 * 86400;
const OLD_COOKIE = 'ri_mc'; // first version (10 Dec 2026): signed start time of the price window

const ABC = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';
function rand(n) {
  const b = crypto.getRandomValues(new Uint8Array(n));
  return Array.from(b, x => ABC[x % ABC.length]).join('');
}
export function normCode(c) { return String(c || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 16); }

export async function getRec(env, id) {
  if (!id) return null;
  try { return JSON.parse((await env.CODES.get(`mcr:${id}`)) || 'null'); } catch { return null; }
}
export async function putRec(env, rec) {
  await env.CODES.put(`mcr:${rec.id}`, JSON.stringify(rec), { expirationTtl: TTL });
}

// Sign-up: one code per email address. Signing up again keeps the first code and its clock.
export async function codeForEmail(env, email, now = Date.now()) {
  const known = await env.CODES.get(`mce:${email}`);
  if (known) { const rec = await getRec(env, known); if (rec) return { rec, isNew: false }; }
  let id = '';
  for (let i = 0; i < 5 && !id; i++) { const c = 'MC' + rand(6); if (!(await env.CODES.get(`mcr:${c}`))) id = c; }
  const rec = { id, kind: 'code', email, signup: now, firstOpen: null, bonusStart: null };
  await putRec(env, rec);
  await env.CODES.put(`mce:${email}`, id, { expirationTtl: TTL });
  return { rec, isNew: true };
}

export function windows(rec) {
  const accessStart = rec.kind === 'code' ? rec.signup : rec.firstOpen;
  return {
    accessEnd: accessStart ? accessStart + ACCESS_DAYS * DAY : null,
    bonusEnd: rec.bonusStart ? rec.bonusStart + BONUS_HOURS * HOUR : null,
    priceEnd: rec.firstOpen ? rec.firstOpen + PRICE_DAYS * DAY : null,
  };
}
// access | bonus | bonus-ready (bonus not started yet) | closed
export function stateOf(rec, now) {
  const w = windows(rec);
  if (!w.accessEnd || now < w.accessEnd) return 'access';
  if (!rec.bonusStart) return 'bonus-ready';
  return now < w.bonusEnd ? 'bonus' : 'closed';
}
export function priceActive(rec, now) {
  const w = windows(rec);
  return !!w.priceEnd && now < w.priceEnd;
}

function cookieVal(request, name) {
  const m = (request.headers.get('Cookie') || '').match(new RegExp(`(?:^|;\\s*)${name}=([^;]+)`));
  return m ? decodeURIComponent(m[1]) : null;
}
export async function recFromCookie(env, request) {
  const id = await readSigned(env, cookieVal(request, MC_COOKIE));
  return id ? await getRec(env, id) : null;
}
export async function mcCookie(env, id) {
  return `${MC_COOKIE}=${encodeURIComponent(await signValue(env, id))}; Path=/; Max-Age=${TTL}; HttpOnly; Secure; SameSite=Lax`;
}
// Visitors from the first version keep the price window they already started.
async function oldStart(env, request) {
  const v = await readSigned(env, cookieVal(request, OLD_COOKIE));
  return v && /^\d{13}$/.test(v) ? Number(v) : null;
}

// The page asks with open=1: records the first open and starts the bonus when it is due.
// Returns { rec, setCookie } (setCookie when the browser should switch to / remember this record).
export async function resolve(env, request, { code = '', open = false, now = Date.now() } = {}) {
  let rec = null, setCookie = false;
  const c = normCode(code);
  if (c) { rec = await getRec(env, c); if (rec) setCookie = true; }
  if (!rec) rec = await recFromCookie(env, request);
  if (!rec && open) {
    rec = { id: 'A' + rand(10), kind: 'anon', firstOpen: (await oldStart(env, request)) || now, bonusStart: null };
    await putRec(env, rec);
    setCookie = true;
  }
  if (rec && open) {
    let changed = false;
    if (!rec.firstOpen) { rec.firstOpen = now; changed = true; }
    if (stateOf(rec, now) === 'bonus-ready') { rec.bonusStart = now; changed = true; }
    if (changed) await putRec(env, rec);
  }
  if (rec && cookieVal(request, MC_COOKIE) == null) setCookie = true;
  return { rec, setCookie };
}

export function publicState(rec, now) {
  if (!rec) return { state: 'none', priceActive: false, now };
  const w = windows(rec), state = stateOf(rec, now);
  const open = state === 'access' || state === 'bonus';
  return {
    state, now,
    accessEnd: w.accessEnd, bonusEnd: w.bonusEnd, priceEnd: w.priceEnd,
    priceActive: priceActive(rec, now),
    video: open ? VIDEO_ID : null,
    code: rec.kind === 'code' ? rec.id : null,
  };
}
