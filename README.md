# Startup Business Intelligence

**Analisa data 5000 perusahaan startup YC: dari scraping, statistik, visualisasi, sampai dashboard dan notebook interaktif.**

Dataset bisnis hasil scraping API publik [yc-oss](https://yc-oss.github.io/api/) (mirror data perusahaan Y Combinator), lalu dianalisa untuk menghasilkan keputusan bisnis berbasis data.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-3.0-150458?logo=pandas&logoColor=white)
![matplotlib](https://img.shields.io/badge/matplotlib-3.11-11557C)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![Rows](https://img.shields.io/badge/dataset-5%2C000%20rows-2E86AB)
![Columns](https://img.shields.io/badge/dataset-25%20columns-A23B72)

---

## Highlight temuan

| # | Temuan | Angka |
|---|---|---|
| 1 | Industri **berpengaruh signifikan** terhadap outcome perusahaan | Chi-square p < 0.05 |
| 2 | **Fintech & Education** = kategori *GOLDEN* (exit tinggi, risiko rendah) | exit ~34%, failed ~19-23% |
| 3 | **Consumer** = sektor paling berisiko | failed **48%** |
| 4 | **Kohort muda belum bisa dinilai** - butuh waktu | exit 38% (2005-10) -> 9% (2021-25) |
| 5 | **Tim kecil yang tidak tumbuh = red flag** | median tim gagal = 3 orang |
| 6 | **Sub-sektor terbaik** | Analytics 55.6% exit, Infrastructure 46.2% |
| 7 | **USA dominan**, disusul India & UK | 57% vs 3.6% vs 2.8% |

> Rekomendasi: prioritaskan Fintech/Education/Analytics, hindari model Consumer murni, jangan menilai startup < 5 tahun, dan waspadai tim kecil tanpa pertumbuhan.

---

## Struktur repository

```
startup-business-data/
├── yc_startups_5000.csv          # Dataset utama: 5000 baris x 25 kolom
├── executive_analysis.py         # Analisa eksekutif -> executive_analysis_report.md
├── decision_analysis.py          # Analisa decision-grade -> decision_analysis_report.md
├── make_charts.py                # 4 visualisasi -> charts/*.png
├── make_dashboard.py             # Dashboard HTML self-contained -> dashboard.html
├── build_notebook.py             # Builder Jupyter notebook -> analisa_startup.ipynb
├── analisa_startup.ipynb         # Notebook interaktif (sudah dieksekusi)
├── dashboard.html                # Dashboard interaktif (buka di browser)
├── charts/                       # Chart PNG hasil make_charts.py
├── README.md                     # Dokumentasi ini
└── TODO.md                       # Checklist task & progress
```

## Dataset

**`yc_startups_5000.csv`** - 5000 baris, 25 kolom, rentang batch 2005-2025, 9 industri, 59 sub-industri, 136 negara.

| Kelompok | Kolom |
|---|---|
| Identitas | `row_no, id, name, slug, website, yc_url` |
| Deskripsi | `one_liner, long_description` |
| Klasifikasi | `industry, subindustry, tags` |
| Waktu | `batch, batch_season, batch_year, launched_year` |
| Kondisi | `status, stage, team_size, is_hiring, top_company, nonprofit` |
| Lokasi | `all_locations, city, country, regions` |

## Quick start

```bash
git clone <url-repo> && cd startup-business-data

python3 executive_analysis.py     # laporan eksekutif
python3 decision_analysis.py      # laporan decision-grade (chi-square, CI 95%)
python3 make_charts.py            # chart PNG -> charts/
python3 make_dashboard.py         # dashboard.html
python3 build_notebook.py         # build notebook
jupyter nbconvert --to notebook --execute --inplace analisa_startup.ipynb
open dashboard.html               # lihat dashboard di browser
```

## Metodologi

1. **Data quality audit** - cek missing value & duplikat.
2. **Cohort analysis** - hanya kohort matang (batch <= 2018) dipakai untuk menilai outcome, agar tidak bias.
3. **Uji signifikansi** - chi-square (p-value dihitung manual via distribusi chi2).
4. **Confidence interval** - metode Wilson 95%.
5. **Risk-reward matrix** - klasifikasi GOLDEN / HIGH-RISK HIGH-REWARD / STABLE / HINDARI.
6. **Visualisasi & dashboard** - matplotlib + HTML self-contained.

## Requirement

Python 3.13, `pandas`, `matplotlib`, `jupyter`/`nbconvert`. `scipy` & `sklearn` **tidak** diperlukan - statistik dihitung manual.

## Keterbatasan

- Data hanya perusahaan YC, bukan seluruh startup dunia.
- `Acquired` tidak selalu sukses besar; `Inactive` bisa berarti tutup atau berhenti operasi.
- Uji chi-square menunjukkan asosiasi, bukan sebab-akibat.
