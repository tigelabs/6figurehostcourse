// Masterclass access and price windows for this visitor (see src/mc.js).
// GET /api/mc?open=1&c=CODE  -> the masterclass page: records the first open / starts the bonus.
// GET /api/mc                -> read only (the checkout page).
// Answer: { state: access|bonus|closed|none, accessEnd, bonusEnd, priceEnd, priceActive, video, now }
//   video (the YouTube id) is only sent while the masterclass is open.
import { json } from '../../src/lib.js';
import { resolve, publicState, mcCookie, VIDEO_ID } from '../../src/mc.js';

export async function onRequestGet({ request, env }) {
  const url = new URL(request.url);
  // Local tests only: MC_TEST=1 lets ?now=<ms> move the clock.
  const now = env.MC_TEST === '1' && /^\d{13}$/.test(url.searchParams.get('now') || '') ? Number(url.searchParams.get('now')) : Date.now();
  if (!env.SESSION_SECRET || !env.CODES) return json({ state: 'access', priceActive: false, video: VIDEO_ID, now, error: 'not configured' });
  const { rec, setCookie } = await resolve(env, request, {
    code: url.searchParams.get('c') || '',
    open: url.searchParams.get('open') === '1',
    now,
  });
  const headers = {};
  if (rec && setCookie) headers['Set-Cookie'] = await mcCookie(env, rec.id);
  return json(publicState(rec, now), 200, headers);
}
