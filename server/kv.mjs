// A small stand-in for the Cloudflare KV namespace "CODES", so the code in functions/ and src/
// runs unchanged on Hostinger. Data lives in MySQL (table `kv`). Without DB_* settings it falls
// back to a JSON file, which is only meant for local testing.
import fs from 'node:fs';
import path from 'node:path';

const now = () => Math.floor(Date.now() / 1000);

function expiryOf(opts) {
  if (!opts) return null;
  if (opts.expiration) return Number(opts.expiration);
  if (opts.expirationTtl) return now() + Math.max(60, Number(opts.expirationTtl));
  return null;
}

function decode(raw, type) {
  if (raw == null) return null;
  const t = typeof type === 'string' ? type : type && type.type;
  if (t === 'json') { try { return JSON.parse(raw); } catch { return null; } }
  if (t === 'arrayBuffer') return new TextEncoder().encode(raw).buffer;
  return raw;
}

export async function createKV(env) {
  if (env.DB_NAME && env.DB_USER) return mysqlKV(env);
  return fileKV(env.KV_FILE || path.resolve('.data/kv.json'));
}

async function mysqlKV(env) {
  const mysql = await import('mysql2/promise');
  const pool = mysql.createPool({
    host: !env.DB_HOST || env.DB_HOST === 'localhost' ? '127.0.0.1' : env.DB_HOST, port: Number(env.DB_PORT || 3306),
    user: env.DB_USER, password: env.DB_PASSWORD, database: env.DB_NAME,
    connectionLimit: 5, charset: 'utf8mb4',
  });
  await pool.query(`CREATE TABLE IF NOT EXISTS kv (
    k VARCHAR(512) CHARACTER SET utf8mb4 COLLATE utf8mb4_bin NOT NULL PRIMARY KEY,
    v MEDIUMTEXT NOT NULL,
    exp BIGINT NULL,
    INDEX (exp)
  ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4`);
  // Remove expired keys now and then.
  const sweep = () => pool.query('DELETE FROM kv WHERE exp IS NOT NULL AND exp < ?', [now()]).catch(() => {});
  sweep(); setInterval(sweep, 3600e3).unref();

  return {
    async get(key, type) {
      const [rows] = await pool.query('SELECT v FROM kv WHERE k = ? AND (exp IS NULL OR exp >= ?)', [String(key), now()]);
      return decode(rows.length ? rows[0].v : null, type);
    },
    async put(key, value, opts) {
      const v = typeof value === 'string' ? value : String(value);
      await pool.query('INSERT INTO kv (k, v, exp) VALUES (?, ?, ?) ON DUPLICATE KEY UPDATE v = VALUES(v), exp = VALUES(exp)', [String(key), v, expiryOf(opts)]);
    },
    async delete(key) { await pool.query('DELETE FROM kv WHERE k = ?', [String(key)]); },
    async list(opts = {}) {
      const prefix = opts.prefix || '', limit = Math.min(Number(opts.limit) || 1000, 1000);
      const after = opts.cursor ? Buffer.from(opts.cursor, 'base64url').toString() : '';
      const [rows] = await pool.query(
        'SELECT k, exp FROM kv WHERE k LIKE ? AND k > ? AND (exp IS NULL OR exp >= ?) ORDER BY k LIMIT ?',
        [prefix.replace(/[\\%_]/g, (c) => '\\' + c) + '%', after, now(), limit + 1]);
      const more = rows.length > limit, page = rows.slice(0, limit);
      return {
        keys: page.map((r) => (r.exp ? { name: r.k, expiration: Number(r.exp) } : { name: r.k })),
        list_complete: !more,
        cursor: more ? Buffer.from(page[page.length - 1].k).toString('base64url') : undefined,
      };
    },
    pool,
  };
}

// Keys that only this server needs (session signing, admin tools) are made once and kept in MySQL,
// so nobody has to type them anywhere. A value set in Hostinger's environment variables wins.
export async function ensureGeneratedKeys(env, names) {
  const pool = env.CODES.pool; if (!pool) return;
  await pool.query('CREATE TABLE IF NOT EXISTS config (name VARCHAR(64) NOT NULL PRIMARY KEY, value TEXT NOT NULL) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4');
  const { randomBytes } = await import('node:crypto');
  for (const name of names) {
    if (env[name]) continue;
    await pool.query('INSERT IGNORE INTO config (name, value) VALUES (?, ?)', [name, randomBytes(36).toString('base64url')]);
    const [rows] = await pool.query('SELECT value FROM config WHERE name = ?', [name]);
    if (rows.length) env[name] = rows[0].value;
  }
}

function fileKV(file) {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  let data = {};
  try { data = JSON.parse(fs.readFileSync(file, 'utf8')); } catch {}
  const save = () => fs.writeFileSync(file, JSON.stringify(data));
  const live = (k) => data[k] && (!data[k].exp || data[k].exp >= now());
  return {
    async get(key, type) { return decode(live(key) ? data[key].v : null, type); },
    async put(key, value, opts) { data[key] = { v: String(value), exp: expiryOf(opts) }; save(); },
    async delete(key) { delete data[key]; save(); },
    async list(opts = {}) {
      const prefix = opts.prefix || '', limit = Math.min(Number(opts.limit) || 1000, 1000);
      const after = opts.cursor ? Buffer.from(opts.cursor, 'base64url').toString() : '';
      const keys = Object.keys(data).filter((k) => k.startsWith(prefix) && k > after && live(k)).sort();
      const page = keys.slice(0, limit), more = keys.length > limit;
      return { keys: page.map((name) => ({ name })), list_complete: !more, cursor: more ? Buffer.from(page[page.length - 1]).toString('base64url') : undefined };
    },
  };
}
