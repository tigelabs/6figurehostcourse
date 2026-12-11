// Temporary, for the move from Cloudflare to Hostinger (Dec 2026).
// Gives the stored course records (access codes, linked emails, progress, team login hash) to the
// Hostinger server, which asks for them itself. Only answers on Cloudflare (RECORDS_SOURCE=1) and
// only with the shared RECORDS_TOKEN. No settings or API keys are included.
// Delete this file once the move is finished.
export async function onRequestPost({ request, env }) {
  const token = request.headers.get('x-records-token') || '';
  if (env.RECORDS_SOURCE !== '1' || !env.RECORDS_TOKEN || env.RECORDS_TOKEN.length < 32 || !(await same(token, env.RECORDS_TOKEN))) {
    return new Response('Not found', { status: 404 });
  }
  const records = [];
  let cursor;
  do {
    const page = await env.CODES.list({ cursor, limit: 1000 });
    for (const k of page.keys) {
      const v = await env.CODES.get(k.name);
      if (v != null) records.push({ k: k.name, v, exp: k.expiration || null });
    }
    cursor = page.list_complete ? undefined : page.cursor;
  } while (cursor);
  return new Response(JSON.stringify({ at: new Date().toISOString(), records }), { headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
}

async function same(a, b) {
  const enc = new TextEncoder();
  const [x, y] = await Promise.all([crypto.subtle.digest('SHA-256', enc.encode(a)), crypto.subtle.digest('SHA-256', enc.encode(b))]);
  const p = new Uint8Array(x), q = new Uint8Array(y);
  let d = 0; for (let i = 0; i < p.length; i++) d |= p[i] ^ q[i];
  return d === 0;
}
