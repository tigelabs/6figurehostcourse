import { json } from '../../src/lib.js';
import { codeForEmail } from '../../src/mc.js';

// Free masterclass signup: puts the person in the Brevo list that starts the masterclass emails.
// List ID comes from MC_LIST_ID (default 2, "signed up masterclass").
export async function onRequestPost({ request, env }) {
  let b = {};
  try { b = await request.json(); } catch {}
  if (b.website) return json({ ok: true }); // honeypot
  if (Number(b.t || 0) && Date.now() - Number(b.t) < 1500) return json({ ok: true });
  const email = String(b.email || '').trim().toLowerCase().slice(0, 200);
  const first = String(b.first || '').trim().slice(0, 80);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ error: 'Please check your email address.' }, 400);
  if (!first) return json({ error: 'Please add your first name.' }, 400);
  if (!env.BREVO_API_KEY) return json({ error: 'Signups are paused for a moment. Please try again later.' }, 503);

  const ip = request.headers.get('CF-Connecting-IP') || 'x';
  const key = `mc:${ip}:${new Date().toISOString().slice(0, 13)}`;
  try {
    const n = Number((await env.CODES.get(key)) || 0);
    if (n >= 8) return json({ error: 'Too many signups from this connection. Please try again in an hour.' }, 429);
    await env.CODES.put(key, String(n + 1), { expirationTtl: 3600 });
    // The same address can sign up at most twice a day, so nobody can flood someone else's inbox.
    const mk = `mc-mail:${email}:${new Date().toISOString().slice(0, 10)}`;
    const m = Number((await env.CODES.get(mk)) || 0);
    if (m >= 2) return json({ ok: true });
    await env.CODES.put(mk, String(m + 1), { expirationTtl: 86400 });
  } catch {}

  const H = { 'api-key': env.BREVO_API_KEY, 'Content-Type': 'application/json', accept: 'application/json' };

  // WAITLIST MODE (since 11 Dec 2026): the masterclass is being relaunched. Sign-ups go on the Brevo list
  // "Masterclass waitlist" and get a confirmation email (template 87). No access link, no personal code,
  // and the access automation (list 2) is not started. To open the masterclass again, set MC_MODE=open.
  if (env.MC_MODE !== 'open') {
    const wl = await waitlistList(env, H);
    if (!wl) return json({ error: 'That didn’t work. Please try again in a minute.' }, 502);
    const r = await fetch('https://api.brevo.com/v3/contacts', { method: 'POST', headers: H, body: JSON.stringify({ email, attributes: { FIRSTNAME: first }, listIds: [wl], updateEnabled: true }) }).catch(() => new Response('', { status: 599 }));
    if (!r.ok && r.status !== 204) return json({ error: 'That didn’t work. Please try again in a minute.' }, 502);
    await fetch('https://api.brevo.com/v3/smtp/email', {
      method: 'POST', headers: H,
      body: JSON.stringify({ templateId: Number(env.WAITLIST_TEMPLATE_ID || 87), to: [{ email, name: first }], params: { FIRSTNAME: first } }),
    }).catch(() => {});
    return json({ ok: true, waitlist: true });
  }

  const list = Number(env.MC_LIST_ID || 2);
  // Someone already on the list (for example moved over from Flodesk) is taken off first,
  // so being added again starts the emails.
  await fetch(`https://api.brevo.com/v3/contacts/lists/${list}/contacts/remove`, { method: 'POST', headers: H, body: JSON.stringify({ emails: [email] }) }).catch(() => {});
  // Personal masterclass code: access runs 5 days from sign-up (src/mc.js). Saved on the contact as MC_CODE,
  // so the emails can link to /masterclassvideo/?c={{ contact.MC_CODE }}.
  let code = '';
  try { code = (await codeForEmail(env, email)).rec.id; } catch {}
  const site = new URL(request.url).origin;
  const link = `${site}/masterclassvideo/${code ? '?c=' + code : ''}`;
  const contact = { email, attributes: { FIRSTNAME: first, ...(code ? { MC_CODE: code } : {}) }, listIds: [list], updateEnabled: true };
  const add = () => fetch('https://api.brevo.com/v3/contacts', { method: 'POST', headers: H, body: JSON.stringify(contact) }).catch(() => new Response('network error', { status: 599 }));
  let r = await add();
  // The MC_CODE field may not exist in Brevo yet: create it once and try again.
  if (!r.ok && r.status !== 204 && code && /attribute/i.test(await r.clone().text())) {
    await fetch('https://api.brevo.com/v3/contacts/attributes/normal/MC_CODE', { method: 'POST', headers: H, body: JSON.stringify({ type: 'text' }) }).catch(() => {});
    r = await add();
  }
  if (!r.ok && r.status !== 204) return json({ error: 'That didn’t work. Please try again in a minute.', ...(env.MC_TEST === '1' ? { code } : {}) }, 502);
  // Email 1 (the access link) is sent by the Brevo automation "Airbnb masterclass | access link".
  // The old instant email (template 7) is switched off. To send an instant email again, set MC_TEMPLATE_ID.
  const tpl = Number(env.MC_TEMPLATE_ID || 0);
  if (tpl) await fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'POST', headers: H,
    body: JSON.stringify({ templateId: tpl, to: [{ email, name: first }], params: { MC_CODE: code, MC_LINK: link, FIRSTNAME: first } }),
  }).catch(() => {});
  return json({ ok: true, ...(env.MC_TEST === '1' ? { code } : {}) });
}

// The Brevo list "Masterclass waitlist": WAITLIST_LIST_ID if set, otherwise found or created once and remembered in KV.
async function waitlistList(env, H) {
  if (env.WAITLIST_LIST_ID) return Number(env.WAITLIST_LIST_ID);
  const known = await env.CODES.get('cfg:waitlist_list').catch(() => null);
  if (known) return Number(known);
  let id = 0;
  try {
    const j = await fetch('https://api.brevo.com/v3/contacts/lists?limit=50', { headers: H }).then(r => r.json());
    const hit = (j.lists || []).find(l => l.name === 'Masterclass waitlist');
    if (hit) id = hit.id;
    else {
      const c = await fetch('https://api.brevo.com/v3/contacts/lists', { method: 'POST', headers: H, body: JSON.stringify({ name: 'Masterclass waitlist', folderId: 1 }) }).then(r => r.json());
      id = c.id || 0;
    }
  } catch {}
  if (id) await env.CODES.put('cfg:waitlist_list', String(id)).catch(() => {});
  return id;
}
