import { signValue, readSigned } from './lib.js';
// Black Friday for the course (same dates as public/assets/offer.js), Barcelona time:
// 27 Nov 2026 00:00 until the end of 5 Dec 2026. Before and after: regular price.
export const BF_START = Date.parse('2026-11-26T23:00:00Z');
export const BF_END = Date.parse('2026-12-05T23:00:00Z');
export function phase(now = Date.now()) { return now < BF_START ? 'pre' : now < BF_END ? 'bf' : 'after'; }
// Which Stripe price to charge for the course. Prices are set in EUR (USD amount = EUR at 1.156, as a currency option).
// Split pay = 3 monthly payments (cancelled after the 3rd).
const OLD_COURSE_PRICES = {
  one: 'price_1UerPhEuGEmbLNARLCfZSQJN',      // EUR 297 / USD 343
  oneBf: 'price_1UerPoEuGEmbLNARt8C2Ndfi',    // EUR 147 / USD 170
  split: 'price_1UerPpEuGEmbLNAREsE8Ke1k',    // 3 x EUR 99 / USD 114 per month
  splitBf: 'price_1UerPqEuGEmbLNARsFavffvc',  // 3 x EUR 49 / USD 57 per month
};
// New Stripe account "6figurehost" (since Dec 2026). Same amounts, tax-inclusive (Stripe Tax).
export const NEW_ACCOUNT = 'acct_1UhRYrACrTalsXJT';
const NEW_COURSE_PRICES = {
  one: 'price_1UhqDyACrTalsXJTEjck6UxD',
  oneBf: 'price_1UhqE0ACrTalsXJTXOPANV8I',
  split: 'price_1UhqE2ACrTalsXJT2Z4mtdll',
  splitBf: 'price_1UhqE3ACrTalsXJTefdK44en',
};
export const NEW_PRICES = {
  barcelona: 'price_1UhqE5ACrTalsXJTBPFpvb3l',
  bali: 'price_1UhqE7ACrTalsXJTeHCUXOrd',
  calculator: 'price_1UhqE8ACrTalsXJTPyj48LGB',
};
// The Cloudflare variable STRIPE_ACCOUNT says which account the keys belong to.
export const isNewAccount = env => env.STRIPE_ACCOUNT === NEW_ACCOUNT;
// mc = bought from the free masterclass page: after Black Friday it keeps the discounted price (the "masterclass discount").
export function coursePrice(env, plan, now = Date.now(), mc = false) {
  const COURSE_PRICES = isNewAccount(env) ? NEW_COURSE_PRICES : OLD_COURSE_PRICES;
  const ph = phase(now), bf = ph === 'bf' || (mc && ph === 'after');
  if (plan === 'split') return bf ? COURSE_PRICES.splitBf : COURSE_PRICES.split;
  return bf ? COURSE_PRICES.oneBf : COURSE_PRICES.one;
}
export const SPLIT_MONTHS = 3;
// Masterclass discount: each visitor gets MC_DAYS from the first time they open the masterclass page.
// The start time lives in a signed cookie (set by /api/mc?start=1); the checkout only gives the discount inside that window.
export const MC_DAYS = 3, MC_COOKIE = 'ri_mc';
export async function mcWindow(env, request) {
  const m = (request.headers.get('Cookie') || '').match(new RegExp(`(?:^|;\\s*)${MC_COOKIE}=([^;]+)`));
  const v = m ? await readSigned(env, decodeURIComponent(m[1])) : null;
  const start = v && /^\d{13}$/.test(v) ? Number(v) : 0;
  return start ? { start, end: start + MC_DAYS * 864e5 } : null;
}
export async function mcCookie(env, start) {
  return `${MC_COOKIE}=${encodeURIComponent(await signValue(env, String(start)))}; Path=/; Max-Age=${60 * 86400}; HttpOnly; Secure; SameSite=Lax`;
}
