import 'dotenv/config';
import fs from 'fs';
import ws from 'ws';
import { createClient } from '@supabase/supabase-js';

const apply = process.argv.includes('--apply');
const norm = (s: string) => s.toUpperCase().replace(/[^A-Z0-9 ]/g, '').replace(/\s+/g, ' ').trim();
const src: any[] = JSON.parse(fs.readFileSync('scripts/private/nis_siswa_smp7.json', 'utf8'));

// NIS Aulia (9E) & Riva (9A) bentrok 24257028 - menunggu konfirmasi TU
const SKIP = new Set(['AULIA FAUZIAH', 'MUHAMMAD RIVA FAUZAN']);

const sb = createClient(process.env.SUPABASE_URL!, process.env.SUPABASE_SERVICE_ROLE_KEY!, {
  realtime: { transport: ws as any },
  auth: { persistSession: false },
});

const { data: students, error } = await sb.from('students').select('id, full_name, class_name').eq('is_active', true);
if (error) throw error;
const colCheck = await sb.from('students').select('nis').limit(1);
if (colCheck.error) { console.error('❌ Kolom "nis" belum ada. Jalankan SQL ALTER TABLE di Supabase SQL Editor dulu.', colCheck.error.message); process.exit(1); }

const bySrc = new Map<string, any>();
for (const r of src) if (r.C && /^\d{8}$/.test(String(r.C).trim())) bySrc.set(`${r.B}|${norm(r.D)}`, r);

let ok = 0; const missing: string[] = [];
for (const s of students!) {
  const r = bySrc.get(`${s.class_name}|${norm(s.full_name)}`);
  if (SKIP.has(norm(s.full_name)) || !r) { missing.push(`${s.class_name} ${s.full_name}`); continue; }
  ok++;
  if (apply) {
    const { error: e } = await sb.from('students').update({ nis: String(r.C).trim() }).eq('id', s.id);
    if (e) console.error('gagal', s.full_name, e.message);
  }
}
console.log(`${apply ? 'DITERAPKAN' : 'DRY-RUN'}: cocok ${ok} dari ${students!.length}`);
console.log('Tanpa NIS:', missing);
