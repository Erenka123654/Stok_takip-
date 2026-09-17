import { pbkdf2Sync, randomBytes, createHash } from 'node:crypto';
import { readFileSync, writeFileSync, unlinkSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
if (process.env.ENVIRONMENT === 'production') throw new Error('Demo seed üretimde çalışmaz.');
const password = process.env.DEMO_PASSWORD || 'DemoPass!2026';
const salt = randomBytes(16);
const hash = pbkdf2Sync(password, salt, 210000, 32, 'sha256');
const encoded = `pbkdf2$210000$${salt.toString('hex')}$${hash.toString('hex')}`;
const users = [
  ['demo-platform', null, null, 'platform@example.invalid', 'Platform Yönetici', 'platform_admin'],
  ['demo-owner', 'demo-tenant', 'demo-branch-1', 'owner@example.invalid', 'İşletme Sahibi', 'owner'],
  ['demo-manager', 'demo-tenant', 'demo-branch-1', 'manager@example.invalid', 'Servis Yöneticisi', 'manager'],
  ['demo-tech-1', 'demo-tenant', 'demo-branch-1', 'tech1@example.invalid', 'Teknisyen A', 'technician'],
  ['demo-tech-2', 'demo-tenant', 'demo-branch-2', 'tech2@example.invalid', 'Teknisyen B', 'technician']
];
const sqlValue = x => x === null ? 'NULL' : `'${String(x).replaceAll("'", "''")}'`;
const userSql = users.map(([id,tenant,branch,email,name,role]) => `INSERT INTO users(id,tenant_id,branch_id,email,name,password_hash,role) VALUES(${[id,tenant,branch,email,name,encoded,role].map(sqlValue).join(',')});`).join('\n');
const source = readFileSync(new URL('./seed.sql', import.meta.url), 'utf8');
const deterministicId = key => { const h=createHash('sha256').update(key).digest('hex'); return `${h.slice(0,8)}-${h.slice(8,12)}-4${h.slice(13,16)}-8${h.slice(17,20)}-${h.slice(20,32)}`; };
const sql = source.replace('INSERT INTO payments(', `${userSql}\nINSERT INTO payments(`)
  .replace(/demo-(?:tenant|branch-[12]|subscription|status-\d+|customer-\d+|device-\d+|order-\d+|part-\d+|payment-\d+|platform|owner|manager|tech-[12])/g, deterministicId);
const output = new URL('./.wrangler/demo-seed-generated.sql', import.meta.url);
writeFileSync(output, sql);
const wrangler = fileURLToPath(new URL('./node_modules/wrangler/bin/wrangler.js', import.meta.url));
const result = spawnSync(process.execPath, [wrangler,'d1','execute','servistakip-db','--local','--file',fileURLToPath(output)], { stdio:'inherit' });
unlinkSync(output);
if (result.status !== 0) process.exit(result.status || 1);
console.log(`Demo kullanıcıları hazır. Geliştirme şifresi: ${password}`);
