import { normalizeCode, getCode, putCode, makeSession, sessionCookie, json, MAX_DEVICES_DEFAULT, tooMany, countFail, noteLogin } from '../../src/lib.js';

export async function onRequestPost({ request, env }) {
  let body = {};
  try { body = await request.json(); } catch {}
  const code = normalizeCode(body.code);
  const device = String(body.device || '').slice(0, 80);
  if (!code) return json({ error: 'That doesn’t look like a valid code. It looks like HOST-7K4M-Q2XP.' }, 400);
  if (!device) return json({ error: 'Your browser blocked the login. Please enable cookies and try again.' }, 400);

  // Guessing codes: after 20 wrong tries from one connection, wait 15 minutes.
  if (await tooMany(env, request, 'login', 20, 900)) return json({ error: 'Too many attempts. Please wait 15 minutes and try again.' }, 429);
  const rec = await getCode(env, code);
  if (!rec) await countFail(env, request, 'login', 900);
  if (!rec) return json({ error: 'We couldn’t find this code. Please check that you typed it exactly as it appears in your welcome email.' }, 401);
  if (!rec.active) return json({ error: 'This code is no longer active. If you think this is a mistake, email us at contact@rentalinsiders.site.' }, 403);

  const max = Number(env.MAX_DEVICES || MAX_DEVICES_DEFAULT);
  if (!rec.devices.includes(device)) {
    if (rec.devices.length >= max) {
      return json({ error: `This code is already in use on ${max} devices. Email us at contact@rentalinsiders.site and we’ll reset it for you.` }, 403);
    }
    rec.devices.push(device);
  }
  noteLogin(rec, request, device, 'code');
  await putCode(env, rec);
  const token = await makeSession(env, code, device);
  return json({ ok: true }, 200, { 'Set-Cookie': sessionCookie(token) });
}

export async function onRequestGet({ request }) {
  return Response.redirect(new URL('/hostcourse/login', request.url).toString(), 302);
}
