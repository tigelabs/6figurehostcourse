# Notes for Claude sessions working on this repo

## Hosting: Hostinger (since 11 Dec 2026), not Cloudflare

- rentalinsiders.site and 6figurehost.com are served by Hostinger as a Node.js app (`server/index.mjs`).
  Pushing to `main` deploys it automatically.
- DNS for both domains is at Hostinger (nameservers solar/lunar.dns-parking.com). Change DNS records in
  Hostinger, not in Cloudflare.
- **Do not point the domains back to Cloudflare Pages.** The Cloudflare Pages project
  (6figurehost-course) is the old host. Its KV store is no longer updated: buyers, codes and progress
  live in Hostinger's MySQL database. Serving the site from Cloudflare again would split the data.
- Settings: public ones are in `server/defaults.json`. Private keys are Hostinger environment variables.
  When you add a new setting the code reads from `env`, add it to `server/defaults.json` (if public)
  or ask the owner to add it in hPanel (if private).

## Making an access code by hand

Add it to `server/seed-codes.json` (format HOST-XXXX-XXXX, letters from 23456789ABCDEFGHJKMNPQRSTUVWXYZ) and push. The server creates it on start if it doesn't exist. Writing to the old Cloudflare KV does nothing.
