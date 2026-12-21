import os
import subprocess
from pypdf import PdfReader

MAPEL_LIST = [
    "Pendidikan Agama Islam dan Budi Pekerti",
    "Pendidikan Pancasila",
    "Bahasa Indonesia",
    "Matematika",
    "IPA",
    "IPS",
    "Bahasa Inggris",
    "PJOK",
    "Informatika",
    "Seni Musik",
]

rows_html = ""
for idx, mapel in enumerate(MAPEL_LIST, 1):
    rows_html += f"""
    <tr>
      <td class="col-no">{idx}</td>
      <td class="col-mapel">{mapel}</td>
      <td class="col-val"></td>
      <td class="col-val"></td>
      <td class="col-val"></td>
      <td class="col-val"></td>
      <td class="col-val"></td>
      <td class="col-sum"></td>
      <td class="col-avg"></td>
    </tr>
    """

html_content = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Lembar Rekapitulasi & Perhitungan Nilai Rapor (Semester 1-5) - SMPN 7 Kota Serang</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 10mm 11mm 10mm 11mm;
  }}
  @media print {{
    body {{
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
  }}
  * {{
    box-sizing: border-box;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  }}
  body {{
    color: #0f172a;
    font-size: 8.5pt;
    line-height: 1.3;
    margin: 0;
    padding: 0;
  }}

  /* Header */
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 2.5px solid #0f172a;
    padding-bottom: 7px;
    margin-bottom: 9px;
  }}
  .header-left h1 {{
    font-size: 13pt;
    font-weight: 800;
    margin: 0 0 2px 0;
    color: #0f172a;
    letter-spacing: 0.3px;
    text-transform: uppercase;
  }}
  .header-left h2 {{
    font-size: 9.2pt;
    font-weight: 700;
    margin: 0 0 2px 0;
    color: #1d4ed8;
  }}
  .header-left p {{
    margin: 0;
    font-size: 7.5pt;
    color: #475569;
  }}
  .header-badge {{
    text-align: right;
    border: 1.5px solid #1d4ed8;
    background-color: #eff6ff;
    border-radius: 6px;
    padding: 5px 9px;
    min-width: 145px;
  }}
  .header-badge .badge-title {{
    font-size: 7pt;
    font-weight: 800;
    color: #1d4ed8;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }}
  .header-badge .badge-sub {{
    font-size: 7.3pt;
    color: #1e3a8a;
    font-weight: 600;
    margin-top: 1px;
  }}

  /* Identity Box */
  .identity-box {{
    display: grid;
    grid-template-columns: 1.45fr 1fr;
    gap: 6px 16px;
    background-color: #f8fafc;
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 7px 10px;
    margin-bottom: 8px;
  }}
  .id-row {{
    display: flex;
    align-items: flex-end;
    font-size: 8.3pt;
  }}
  .id-label {{
    font-weight: 700;
    color: #334155;
    width: 82px;
    flex-shrink: 0;
  }}
  .id-line {{
    flex: 1;
    border-bottom: 1px dotted #64748b;
    height: 14px;
    margin-left: 4px;
  }}
  .class-options {{
    flex: 1;
    margin-left: 4px;
    font-size: 8pt;
    color: #334155;
    display: flex;
    gap: 9px;
    align-items: center;
  }}
  .cb {{
    display: inline-block;
    width: 9.5px;
    height: 9.5px;
    border: 1.2px solid #334155;
    border-radius: 2px;
    margin-right: 3px;
    vertical-align: -1.5px;
    background: #fff;
  }}

  /* Guide Box */
  .guide-box {{
    background-color: #fffbeb;
    border: 1px solid #fcd34d;
    border-left: 3.5px solid #d97706;
    border-radius: 5px;
    padding: 6px 9px;
    margin-bottom: 9px;
    font-size: 7.4pt;
    color: #451a03;
  }}
  .guide-box .guide-title {{
    font-weight: 800;
    font-size: 7.8pt;
    color: #92400e;
    margin-bottom: 2px;
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }}
  .guide-box ol {{
    margin: 2px 0 0 0;
    padding-left: 15px;
  }}
  .guide-box li {{
    margin-bottom: 1.5px;
  }}

  /* Section Header */
  .section-title {{
    font-size: 8.8pt;
    font-weight: 800;
    color: #0f172a;
    margin: 0 0 5px 0;
    border-left: 3.5px solid #1d4ed8;
    padding-left: 6px;
    text-transform: uppercase;
    letter-spacing: 0.3px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .section-title span.hint {{
    font-size: 7.2pt;
    font-weight: 500;
    color: #64748b;
    text-transform: none;
    letter-spacing: 0;
  }}

  /* Main Table */
  table.score-table {{
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 10px;
    table-layout: fixed;
  }}
  table.score-table th,
  table.score-table td {{
    border: 1px solid #475569;
    padding: 3px 4px;
    vertical-align: middle;
  }}
  table.score-table thead th {{
    background-color: #1e293b;
    color: #ffffff;
    font-weight: 700;
    font-size: 7.4pt;
    text-align: center;
    line-height: 1.2;
  }}
  table.score-table thead tr.subhead th {{
    background-color: #334155;
    font-size: 7pt;
    font-weight: 600;
    padding: 3px 2px;
  }}
  table.score-table thead th.th-calc {{
    background-color: #1e3a8a;
  }}
  table.score-table tbody td {{
    height: 34px;
    background-color: #ffffff;
  }}
  table.score-table tbody tr:nth-child(even) td.col-no,
  table.score-table tbody tr:nth-child(even) td.col-mapel {{
    background-color: #f8fafc;
  }}
  .col-no {{
    width: 5%;
    text-align: center;
    font-weight: 700;
    font-size: 8pt;
    color: #334155;
  }}
  .col-mapel {{
    width: 31%;
    font-weight: 600;
    font-size: 7.9pt;
    padding-left: 6px !important;
    color: #0f172a;
  }}
  .col-val {{
    width: 8.2%;
    text-align: center;
  }}
  .col-sum {{
    width: 11%;
    text-align: center;
    background-color: #f8fafc !important;
  }}
  .col-avg {{
    width: 12%;
    text-align: center;
    background-color: #eff6ff !important;
  }}

  /* Summary Rows */
  table.score-table tfoot td {{
    height: 38px;
    font-weight: 700;
    border-top: 1.5px solid #0f172a;
  }}
  tr.row-total td.summary-label {{
    background-color: #f1f5f9;
    font-size: 7.6pt;
    color: #0f172a;
    padding-left: 6px;
  }}
  tr.row-total td.summary-input {{
    background-color: #ffffff;
    text-align: center;
  }}
  tr.row-avg td.summary-label {{
    background-color: #dbeafe;
    font-size: 7.7pt;
    color: #1e3a8a;
    padding-left: 6px;
  }}
  tr.row-avg td.summary-input {{
    background-color: #ffffff;
    text-align: center;
    border: 1.5px solid #1d4ed8;
  }}
  .cell-muted {{
    background-color: #e2e8f0 !important;
    text-align: center;
    font-size: 6.8pt;
    color: #475569;
    font-weight: 600 !important;
  }}
  .formula-sub {{
    display: block;
    font-size: 6.5pt;
    font-weight: 500;
    color: #475569;
  }}

  /* Part B: Overall Average Calculation */
  .calc-card {{
    border: 1.2px solid #94a3b8;
    border-radius: 6px;
    padding: 8px 10px;
    margin-bottom: 9px;
    background-color: #ffffff;
  }}
  .formula-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 5px;
    margin-top: 5px;
    margin-bottom: 7px;
  }}
  .f-box {{
    flex: 1;
    border: 1px solid #475569;
    border-radius: 4px;
    height: 28px;
    position: relative;
    background: #ffffff;
  }}
  .f-box-label {{
    position: absolute;
    top: -6px;
    left: 50%;
    transform: translateX(-50%);
    background: #ffffff;
    padding: 0 3px;
    font-size: 6.3pt;
    font-weight: 700;
    color: #475569;
    white-space: nowrap;
  }}
  .f-op {{
    font-size: 10.5pt;
    font-weight: 800;
    color: #334155;
    flex-shrink: 0;
  }}
  .f-box.total-box {{
    flex: 1.25;
    border: 1.3px solid #334155;
    background: #f8fafc;
  }}
  .final-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding-top: 5px;
    border-top: 1px dashed #cbd5e1;
  }}
  .final-formula {{
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 8pt;
    font-weight: 700;
    color: #0f172a;
  }}
  .mini-box {{
    display: inline-block;
    width: 68px;
    height: 24px;
    border: 1px solid #475569;
    border-radius: 4px;
    background: #ffffff;
    vertical-align: middle;
  }}
  .final-result-box {{
    display: flex;
    align-items: center;
    gap: 8px;
    background-color: #eff6ff;
    border: 1.8px solid #1d4ed8;
    border-radius: 6px;
    padding: 4px 10px;
  }}
  .final-result-label {{
    font-size: 7.4pt;
    font-weight: 800;
    color: #1e3a8a;
    line-height: 1.2;
    text-align: right;
  }}
  .final-result-input {{
    width: 78px;
    height: 26px;
    border: 1.3px solid #1d4ed8;
    border-radius: 4px;
    background: #ffffff;
  }}
  .crosscheck-note {{
    margin-top: 5px;
    font-size: 7pt;
    color: #475569;
    background: #f8fafc;
    border-radius: 4px;
    padding: 3.5px 7px;
    border: 1px solid #e2e8f0;
  }}

  /* Part C: Reflection & Career Plan */
  .two-col {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 9px;
    margin-bottom: 9px;
  }}
  .ref-box {{
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 7px 9px;
    background: #ffffff;
  }}
  .ref-title {{
    font-size: 7.8pt;
    font-weight: 800;
    color: #0f172a;
    margin-bottom: 5px;
    text-transform: uppercase;
  }}
  .ref-line {{
    display: flex;
    align-items: flex-end;
    margin-bottom: 6px;
    font-size: 7.7pt;
  }}
  .ref-line:last-child {{
    margin-bottom: 0;
  }}
  .ref-num {{
    width: 14px;
    font-weight: 700;
    color: #475569;
  }}
  .ref-dash {{
    flex: 1;
    border-bottom: 1px dotted #64748b;
    height: 13px;
  }}
  .ref-score {{
    width: 58px;
    margin-left: 6px;
    font-size: 7pt;
    color: #64748b;
    border-bottom: 1px dotted #64748b;
    height: 13px;
  }}

  /* Career Plan + Checklist */
  .career-box {{
    border: 1px solid #cbd5e1;
    border-radius: 6px;
    padding: 7px 9px;
    margin-bottom: 9px;
    background: #f8fafc;
  }}
  .career-grid {{
    display: grid;
    grid-template-columns: 1.15fr 1fr;
    gap: 10px;
    align-items: start;
  }}
  .career-row {{
    font-size: 7.8pt;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
  }}
  .career-row:last-child {{
    margin-bottom: 0;
  }}
  .checklist-box {{
    background: #ffffff;
    border: 1px dashed #94a3b8;
    border-radius: 5px;
    padding: 5px 7px;
    font-size: 7pt;
  }}
  .checklist-title {{
    font-weight: 800;
    color: #1e293b;
    margin-bottom: 3px;
    font-size: 7.2pt;
  }}
  .checklist-items {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2.5px 6px;
  }}

  /* Signature Footer */
  .footer-sign {{
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    margin-top: 6px;
    padding-top: 4px;
  }}
  .sign-block {{
    width: 42%;
    text-align: center;
    font-size: 7.8pt;
  }}
  .sign-space {{
    height: 36px;
  }}
  .sign-name-line {{
    border-bottom: 1px solid #334155;
    width: 82%;
    margin: 0 auto 2px auto;
    height: 12px;
  }}
  .doc-foot {{
    margin-top: 6px;
    border-top: 1px solid #e2e8f0;
    padding-top: 3px;
    display: flex;
    justify-content: space-between;
    font-size: 6.7pt;
    color: #64748b;
  }}
</style>
</head>
<body>

  <!-- HEADER -->
  <div class="header">
    <div class="header-left">
      <h1>Lembar Rekapitulasi &amp; Perhitungan Nilai Rapor</h1>
      <h2>Semester 1 s.d. Semester 5 — Persiapan Konseling Karir Kelas IX</h2>
      <p>Layanan Bimbingan dan Konseling (BK) • SMPN 7 Kota Serang • Tahun Ajaran 2026/2027</p>
    </div>
    <div class="header-badge">
      <div class="badge-title">Dokumen Pribadi Siswa</div>
      <div class="badge-sub">Syarat Konseling Karir BK</div>
    </div>
  </div>

  <!-- IDENTITAS -->
  <div class="identity-box">
    <div class="id-row">
      <span class="id-label">Nama Lengkap</span>:
      <span class="id-line"></span>
    </div>
    <div class="id-row">
      <span class="id-label">Kelas</span>:
      <div class="class-options">@@KELAS@@</div>
    </div>
    <div class="id-row">
      <span class="id-label">NISN</span>:
      <span class="id-line"></span>
    </div>
    <div class="id-row">
      <span class="id-label">Tanggal Isi</span>:
      <span class="id-line"></span>
    </div>
  </div>

  <!-- PETUNJUK PENGISIAN -->
  <div class="guide-box">
    <div class="guide-title">Petunjuk Pengisian &amp; Perhitungan Mandiri (Isi Rapi Menggunakan Pulpen):</div>
    <ol>
      <li><b>Base Data Nilai:</b> Salin seluruh nilai rapor asli dari <b>Semester 1 sampai Semester 5</b> untuk 10 mata pelajaran di tabel bawah ini.</li>
      <li><b>Rata-Rata per Semester (Ke Bawah):</b> Jumlahkan nilai ke-10 mapel pada tiap kolom semester, lalu <b>dibagi 10</b> untuk memperoleh rata-rata per semester.</li>
      <li><b>Rata-Rata per Mapel Smt 1–5 (Ke Samping):</b> Jumlahkan nilai tiap mapel dari Smt 1 s.d. Smt 5, lalu <b>dibagi 5</b>. <i>Contoh Matematika: 85 + 80 + 87 + 88 + 89 = 429 → Rata-rata = 429 ÷ 5 = <b>85,8</b></i>.</li>
      <li><b>Rata-Rata Keseluruhan (Bagian B):</b> Jumlahkan kelima hasil <b>Rata-Rata per Semester (Smt 1 s.d. 5)</b>, lalu <b>dibagi 5</b>.</li>
    </ol>
  </div>

  <!-- BAGIAN A: TABEL UTAMA -->
  <div class="section-title">
    <span>A. Tabel Base Data &amp; Rekapitulasi Nilai Rapor (Semester 1 – 5)</span>
    <span class="hint">Tulis angka dengan jelas (gunakan 1–2 angka di belakang koma untuk rata-rata)</span>
  </div>

  <table class="score-table">
    <thead>
      <tr>
        <th rowspan="2" style="width: 5%;">No</th>
        <th rowspan="2" style="width: 31%;">Mata Pelajaran</th>
        <th colspan="5">Nilai Rapor per Semester (Base Data)</th>
        <th colspan="2" class="th-calc">Rekap per Mapel (Smt 1–5)</th>
      </tr>
      <tr class="subhead">
        <th style="width: 8.2%;">Smt 1<br><span style="font-weight:400; font-size:6.3pt;">(VII-1)</span></th>
        <th style="width: 8.2%;">Smt 2<br><span style="font-weight:400; font-size:6.3pt;">(VII-2)</span></th>
        <th style="width: 8.2%;">Smt 3<br><span style="font-weight:400; font-size:6.3pt;">(VIII-1)</span></th>
        <th style="width: 8.2%;">Smt 4<br><span style="font-weight:400; font-size:6.3pt;">(VIII-2)</span></th>
        <th style="width: 8.2%;">Smt 5<br><span style="font-weight:400; font-size:6.3pt;">(IX-1)</span></th>
        <th class="th-calc" style="width: 11%;">Jumlah<br><span style="font-weight:400; font-size:6.3pt;">(Smt 1+..+5)</span></th>
        <th class="th-calc" style="width: 12%;">Rata-Rata<br><span style="font-weight:400; font-size:6.3pt;">(Jumlah ÷ 5)</span></th>
      </tr>
    </thead>
    <tbody>
      {rows_html}
    </tbody>
    <tfoot>
      <tr class="row-total">
        <td colspan="2" class="summary-label">
          JUMLAH NILAI 10 MAPEL PER SEMESTER
          <span class="formula-sub">(Jumlahkan nilai Mapel No. 1 s.d. 10 ke bawah)</span>
        </td>
        <td class="summary-input"></td>
        <td class="summary-input"></td>
        <td class="summary-input"></td>
        <td class="summary-input"></td>
        <td class="summary-input"></td>
        <td colspan="2" class="cell-muted">tidak perlu diisi</td>
      </tr>
      <tr class="row-avg">
        <td colspan="2" class="summary-label">
          RATA-RATA NILAI PER SEMESTER
          <span class="formula-sub">(Jumlah Nilai per Semester ÷ 10 Mapel)</span>
        </td>
        <td class="summary-input"></td>
        <td class="summary-input"></td>
        <td class="summary-input"></td>
        <td class="summary-input"></td>
        <td class="summary-input"></td>
        <td colspan="2" class="cell-muted">tidak perlu diisi</td>
      </tr>
    </tfoot>
  </table>

  <!-- BAGIAN B: RATA-RATA KESELURUHAN -->
  <div class="section-title" style="page-break-before: always;">
    <span>B. Perhitungan Rata-Rata Keseluruhan (Gabungan Semester 1 – 5)</span>
    <span class="hint">Salin dari baris "Rata-Rata Nilai per Semester" tabel A</span>
  </div>

  <div class="calc-card">
    <div style="font-size: 7.4pt; font-weight: 700; color: #334155; margin-bottom: 4px;">
      Langkah 1: Salin 5 angka dari baris "RATA-RATA NILAI PER SEMESTER" di tabel A ke kotak di bawah, lalu jumlahkan.
    </div>
    <div class="formula-row">
      <div class="f-box"><span class="f-box-label">Rata Smt 1</span></div>
      <div class="f-op">+</div>
      <div class="f-box"><span class="f-box-label">Rata Smt 2</span></div>
      <div class="f-op">+</div>
      <div class="f-box"><span class="f-box-label">Rata Smt 3</span></div>
      <div class="f-op">+</div>
      <div class="f-box"><span class="f-box-label">Rata Smt 4</span></div>
      <div class="f-op">+</div>
      <div class="f-box"><span class="f-box-label">Rata Smt 5</span></div>
      <div class="f-op">=</div>
      <div class="f-box total-box"><span class="f-box-label">Total (5 Smt)</span></div>
    </div>
    <div class="final-row">
      <div class="final-formula">
        <span>Langkah 2: Ambil angka "Total" di atas, lalu bagi 5 &rarr; <b>Total &divide; 5</b> =</span>
      </div>
      <div class="final-result-box">
        <div class="final-result-label">RATA-RATA KESELURUHAN<br>(SEMESTER 1 – 5)</div>
        <div class="final-result-input"></div>
      </div>
    </div>
    <div class="crosscheck-note"><b>Contoh:</b> Rata Smt 1–5 = 84 + 85 + 86 + 87 + 88 → Total = 430 → 430 ÷ 5 = <b>86</b> (Rata-Rata Keseluruhan).</div>
  </div>

  <!-- BAGIAN C: REFLEKSI & RENCANA KARIR -->
  <div class="section-title">
    <span>C. Pemetaan Kekuatan Akademik &amp; Rencana Lanjut Studi</span>
    <span class="hint">Diisi siswa sebagai bahan diskusi konseling karir</span>
  </div>

  <div class="two-col">
    <div class="ref-box">
      <div class="ref-title">3 Mata Pelajaran dengan Rata-Rata Tertinggi</div>
      <div class="ref-line"><span class="ref-num">1.</span><span class="ref-dash"></span><span class="ref-score">Nilai:</span></div>
      <div class="ref-line"><span class="ref-num">2.</span><span class="ref-dash"></span><span class="ref-score">Nilai:</span></div>
      <div class="ref-line"><span class="ref-num">3.</span><span class="ref-dash"></span><span class="ref-score">Nilai:</span></div>
    </div>
    <div class="ref-box">
      <div class="ref-title">3 Mata Pelajaran yang Masih Perlu Ditingkatkan</div>
      <div class="ref-line"><span class="ref-num">1.</span><span class="ref-dash"></span><span class="ref-score">Nilai:</span></div>
      <div class="ref-line"><span class="ref-num">2.</span><span class="ref-dash"></span><span class="ref-score">Nilai:</span></div>
      <div class="ref-line"><span class="ref-num">3.</span><span class="ref-dash"></span><span class="ref-score">Nilai:</span></div>
    </div>
  </div>

  <div class="career-box">
    <div class="career-grid">
      <div>
        <div class="career-row">
          <b>Rencana Lanjut Studi:</b>
          <span><span class="cb"></span>SMA</span>
          <span><span class="cb"></span>SMK</span>
          <span><span class="cb"></span>MA</span>
          <span><span class="cb"></span>Lainnya: __________</span>
        </div>
        <div class="career-row" style="margin-top: 7px;">
          <b>Sekolah / Jurusan Tujuan:</b>
          <span style="flex:1; border-bottom: 1px dotted #64748b; height: 13px; min-width: 120px;"></span>
        </div>
        <div class="career-row" style="margin-top: 7px;">
          <b>Cita-cita / Minat Karir:</b>
          <span style="flex:1; border-bottom: 1px dotted #64748b; height: 13px; min-width: 120px;"></span>
        </div>
      </div>
      <div class="checklist-box">
        <div class="checklist-title">Checklist Berkas Wajib Konseling Karir (Print):</div>
        <div class="checklist-items">
          <span><span class="cb"></span>Biodata Siswa</span>
          <span><span class="cb"></span>Jenis Kepribadian</span>
          <span><span class="cb"></span>Gaya Belajar</span>
          <span><span class="cb"></span>Kartu Sosiometri</span>
          <span><span class="cb"></span>Kecerdasan Majemuk</span>
          <span><span class="cb"></span>Laporan BDI</span>
          <span><span class="cb"></span>Minat Bakat</span>
          <span><span class="cb"></span><b>Rekap Nilai (Lembar Ini)</b></span>
        </div>
      </div>
    </div>
  </div>

  <!-- PENGESAHAN -->
  <div class="footer-sign">
    <div class="sign-block">
      <div>Diisi dengan jujur sesuai rapor asli oleh,</div>
      <div style="font-weight: 700; margin-top: 1px;">Peserta Didik</div>
      <div class="sign-space"></div>
      <div class="sign-name-line"></div>
      <div style="font-size: 7pt; color: #64748b;">(Nama Lengkap &amp; Tanda Tangan)</div>
    </div>
    <div class="sign-block">
      <div>Diverifikasi saat Konseling Karir,</div>
      <div style="font-weight: 700; margin-top: 1px;">Guru Bimbingan dan Konseling</div>
      <div class="sign-space"></div>
      <div style="font-weight: 700; text-decoration: underline;">@@NAMA@@</div>
      <div style="font-size: 7pt; color: #64748b;">NIP. @@NIP@@</div>
    </div>
  </div>

  <div class="doc-foot">
    <span>Portal Hasil Asesmen BK — https://portal-asesmenbk.netlify.app/</span>
    <span>Bimbingan &amp; Konseling Kelas IX • SMPN 7 Kota Serang</span>
  </div>

</body>
</html>
"""

def run_pdf(html_file, pdf_file):
    cmd = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "--headless=new", "--disable-gpu", "--no-sandbox",
        "--user-data-dir=/tmp/chrome-pdf-profile",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        os.path.abspath(html_file),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("Chrome error:", r.stderr)
    print(pdf_file, "pages:", len(PdfReader(pdf_file).pages))


GURU = [
    ("Prawita_9E-9H", "Prawita Mepilianti, S.Pd.", "199605102023212012", ["9E", "9F", "9G", "9H"]),
    ("Awit_9A-9D", "Awit Pujiatin, S.Pd.", "197608152023212002", ["9A", "9B", "9C", "9D"]),
]

for tag, nama, nip, kls in GURU:
    kelas_html = "".join(f'<span><span class="cb"></span>{k}</span>' for k in kls)
    html_file = f"scripts/Template_Rekap_Nilai_{tag}.html"
    pdf_file = f"Template_Rekap_Nilai_Rapor_Smt_1-5_{tag}.pdf"
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content.replace("@@NAMA@@", nama).replace("@@NIP@@", nip).replace("@@KELAS@@", kelas_html))
    run_pdf(html_file, pdf_file)


