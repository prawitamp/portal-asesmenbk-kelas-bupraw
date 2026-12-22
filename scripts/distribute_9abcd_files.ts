import fs from 'fs';
import path from 'path';

const BASE = path.join(process.cwd(), 'Data Asesmen Siswa 7E 7F 9E 9F 9G 9H 2026-2027');
const xl: any[] = JSON.parse(fs.readFileSync('scripts/private/nis_siswa_smp7.json', 'utf8'));
const norm = (s: string) => s.toLowerCase().replace(/\.pdf$/i, '').replace(/[^a-z0-9]/g, '');
const CATS: Record<string, string> = {
  BDI: 'bdi', Biodata: 'biodata', GayaBelajar: 'gaya-belajar', JenisKepribadian: 'jenis-kepribadian',
  KecerdasanMajemuk: 'kecerdasan-majemuk', MinatBakat: 'minat-bakat', Sosiometri: 'sosiometri',
};
// Nama di file (lengkap) -> nama di database sekolah (terpotong)
const ALIAS: Record<string, string> = {
  [norm('Alifa Afriyanti')]: 'A AFRIYANTI',
  [norm('Khansa Zalfa Alifah')]: 'KHANSA ZALFA AH',
  [norm('Muhamad Alfi Sahrin')]: 'MUHAMAD ALFI',
  [norm('Alifah Mustajab')]: 'AH MUSTAJAB',
  [norm('Kenzie Rivano Alkhalifi')]: 'KENZIE RIVANO ALKHI',
  [norm('Alif Faturohman')]: 'FATUROHMAN',
};
function lev(a: string, b: string) {
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i, ...Array(b.length).fill(0)]);
  for (let j = 0; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++)
    d[i][j] = Math.min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + (a[i-1] === b[j-1] ? 0 : 1));
  return d[a.length][b.length];
}
let total = 0; const problems: string[] = []; const fuzzy: string[] = [];
for (const cls of ['9A', '9B', '9C', '9D']) {
  const letter = cls[1];
  const classDir = path.join(BASE, cls);
  const students: string[] = xl.filter(r => r.B === cls && r.D).map(r => String(r.D).trim().toUpperCase());
  for (const s of students) fs.mkdirSync(path.join(classDir, s), { recursive: true });
  const lookup = new Map(students.map(s => [norm(s), s]));
  for (const [cat, slug] of Object.entries(CATS)) {
    const catPath = path.join(classDir, `IX ${letter} ${cat}`);
    if (!fs.existsSync(catPath)) { problems.push(`folder hilang: ${catPath}`); continue; }
    for (const f of fs.readdirSync(catPath).filter(f => f.toLowerCase().endsWith('.pdf'))) {
      // nama file: "Nama Siswa-KATEGORI.pdf"
      const raw = f.replace(/\.pdf$/i, '').replace(/-(BDI|Biodata|GayaBelajar|JenisKepribadian|KecerdasanMajemuk|BakatMinat|MinatBakat|Sosiometri)$/i, '').trim();
      let target = lookup.get(norm(raw)) ?? lookup.get(norm(ALIAS[norm(raw)] || ''));
      if (!target) {
        const n = norm(raw);
        let best: [number, string] = [99, ''];
        for (const [k, v] of lookup) { const dd = lev(n, k); if (dd < best[0]) best = [dd, v]; }
        if (best[0] <= 3) { target = best[1]; fuzzy.push(`${cls}: "${raw}" -> "${target}" (selisih ${best[0]})`); }
      }
      if (!target) { problems.push(`${cls}/${f}: tidak cocok`); continue; }
      fs.copyFileSync(path.join(catPath, f), path.join(classDir, target, `${raw}-${slug}.pdf`));
      total++;
    }
  }
  const empty = students.filter(s => fs.readdirSync(path.join(classDir, s)).filter(x => x.endsWith('.pdf')).length !== 7);
  console.log(`${cls}: ${students.length} siswa; tidak lengkap 7 file:`, empty);
}
console.log('Total file disalin:', total);
console.log('Fuzzy match:', fuzzy);
console.log('Masalah:', problems);
