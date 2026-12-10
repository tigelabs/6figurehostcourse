// Masterclass discount window, per visitor.
// GET /api/mc          -> {active, start, end}   (reads the signed cookie)
// GET /api/mc?start=1  -> same, but starts the 3-day window now if this visitor has none yet.
import { json } from '../../src/lib.js';
import { mcWindow, mcCookie, MC_DAYS } from '../../src/offer.js';

export async function onRequestGet({ request, env }) {
  let w = await mcWindow(env, request);
  const headers = { 'Cache-Control': 'no-store' };
  if (!w && new URL(request.url).searchParams.get('start') === '1' && env.SESSION_SECRET) {
    const start = Date.now();
    w = { start, end: start + MC_DAYS * 864e5 };
    headers['Set-Cookie'] = await mcCookie(env, start);
  }
  const now = Date.now();
  return json({ active: !!w && now < w.end, start: w ? w.start : null, end: w ? w.end : null, now }, 200, headers);
}
