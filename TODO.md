# TODO - Startup Business Data Analysis

Folder: `/Users/mac/Documents/startup-business-data/`
Sumber data: API publik yc-oss (perusahaan Y Combinator)

## Task list

- [x] **#1 Scrape & build dataset** -> `yc_startups_5000.csv`
      - 5000 baris x 25 kolom, kolom: identitas, deskripsi, industri, batch, status, stage, tim, lokasi
      - Script: `scrape_and_build_csv.py` (ada di folder business-scraping-analysis)
      - Validasi: `wc -l` = 5024 (5000 + header), terbaca pandas tanpa error

- [x] **#2 Executive analysis** -> `executive_analysis_report.md`
      - Audit kualitas data, outcome per kohort, industri vs outcome,
        sub-industri terbaik, geografi, tim & hiring, kesimpulan
      - Script: `executive_analysis.py`
      - Validasi: file laporan terbuat, exit-rate kohort menurun drastis

- [x] **#3 Decision-grade analysis** -> `decision_analysis_report.md`
      - Uji chi-square (p-value), exit-rate + 95% CI per industri,
        risk-reward matrix, survival curve, team-size vs outcome, decision matrix
      - Script: `decision_analysis.py`
      - Validasi: hasil signifikan (p < 0.05), matrix terisi, kohort CSA

- [x] **#4 Visualisasi chart (PNG)** -> `charts/*.png`
      - industri vs exit-rate, survival curve kohort, distribusi tim, negara
      - lib: matplotlib (sudah tersedia)

- [x] **#5 Dashboard HTML interaktif** -> `dashboard.html`
      - ringkasan KPI + tabel + chart inline (self-contained, tanpa server)

- [x] **#6 README dokumentasi** -> `README.md`
      - isi folder, cara jalanin script, temuan utama

- [x] **#7 Jupyter notebook** -> `analisa_startup.ipynb`
      - versi interaktif: audit -> eksplorasi -> outcome -> statistik -> matrix -> kesimpulan
      - 21 cell (12 code), dieksekusi penuh tanpa error, 3 chart inline
      - Script builder: `build_notebook.py`

## Catatan
- Jalankan berurutan #1 -> #6, tiap task divalidasi dulu sebelum lanjut.
- Python 3.13, pandas 3.0.5, matplotlib tersedia; scipy/sklearn TIDAK tersedia
  (statistik dihitung manual di `decision_analysis.py`).
