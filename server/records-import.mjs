// Temporary, for the move from Cloudflare to Hostinger (Dec 2026).
// POST /__records/pull with header x-records-token: the server fetches the course records from the
// old Cloudflare site (functions/api/records-export.js) and stores them in MySQL. Only the SHA-256 of
// the token is kept here. Delete this file (and its use in index.mjs) once the move is finished.
import { createHash, timingSafeEqual } from 'node:crypto';

const TOKEN_SHA256 = '84219855604698feba1533f13b2fb8a91dccc759b40de5083dffb0f64202d621';
const SOURCE = 'https://6figurehost-course.pages.dev/api/records-export';

export async function recordsPull(request, env) {
  const token = request.headers.get('x-records-token') || '';
  const got = createHash('sha256').update(token).digest();
  if (request.method !== 'POST' || !env.CODES.pool || !timingSafeEqual(got, Buffer.from(TOKEN_SHA256, 'hex'))) {
    return new Response('Not found', { status: 404 });
  }
  const res = await fetch(SOURCE, { method: 'POST', headers: { 'x-records-token': token } });
  if (!res.ok) return json({ ok: false, error: 'source answered ' + res.status }, 502);
  const data = await res.json();
  const pool = env.CODES.pool, counts = {};
  for (const r of data.records || []) {
    await pool.query('INSERT INTO kv (k, v, exp) VALUES (?, ?, ?) ON DUPLICATE KEY UPDATE v = VALUES(v), exp = VALUES(exp)', [r.k, r.v, r.exp || null]);
    const p = r.k.split(':')[0]; counts[p] = (counts[p] || 0) + 1;
  }
  return json({ ok: true, copied: (data.records || []).length, byType: counts, sourceTime: data.at });
}

function json(o, status = 200) {
  return new Response(JSON.stringify(o), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
}
