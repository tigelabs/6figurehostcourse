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
// mc = the masterclass price (only inside the visitor's own window, checked in checkout/session.js).
// The "Bf" prices are the discounted ones (first used for Black Friday 2026).
export function coursePrice(env, plan, mc = false) {
  const COURSE_PRICES = isNewAccount(env) ? NEW_COURSE_PRICES : OLD_COURSE_PRICES;
  const bf = !!mc;
  if (plan === 'split') return bf ? COURSE_PRICES.splitBf : COURSE_PRICES.split;
  return bf ? COURSE_PRICES.oneBf : COURSE_PRICES.one;
}
export const SPLIT_MONTHS = 3;
