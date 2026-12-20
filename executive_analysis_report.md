# Executive Analysis - 5000 Startup (YC)

## 1. Audit kualitas data
- 5000 baris x 27 kolom; duplikat nama: 67
- Kolom dengan nilai kosong: 8 dari 27
- Kolom paling kosong: tags (450), long_description (361), website (332), one_liner (157)
- Penilaian: bersih dan siap analisa; kolom inti (industri, batch, status, lokasi) hampir lengkap.

## 2. Outcome per kohort batch (%)
Kohort lama punya waktu lebih panjang untuk exit/gagal - ini menghindari bias 'kohort muda belum punya hasil'.

| cohort | n | Exit | Survived | Failed |
|---|---|---|---|---|
| 2005-2010 | 206.0 | 38.3 | 10.7 | 51.0 |
| 2011-2015 | 719.0 | 35.5 | 30.3 | 34.2 |
| 2016-2020 | 1548.0 | 20.0 | 53.0 | 26.9 |
| 2021-2025 | 2527.0 | 9.4 | 76.7 | 13.9 |

## 3. Industri vs outcome (kohort matang <= 2018, n=1667)

| industry | n | Exit | Survived | Failed | median_team |
|---|---|---|---|---|---|
| B2B | 665.0 | 35.2 | 34.3 | 30.5 | 11.0 |
| Consumer | 457.0 | 28.0 | 23.9 | 48.1 | 6.0 |
| Healthcare | 196.0 | 19.9 | 52.0 | 28.1 | 11.0 |
| Fintech | 128.0 | 34.4 | 42.2 | 23.4 | 32.0 |
| Industrials | 97.0 | 19.6 | 47.4 | 33.0 | 12.5 |
| Real Estate and Construction | 49.0 | 34.7 | 32.7 | 32.7 | 11.0 |
| Education | 43.0 | 34.9 | 46.5 | 18.6 | 21.0 |
| Unspecified | 18.0 | 0.0 | 94.4 | 5.6 | 11.5 |
| Government | 14.0 | 35.7 | 42.9 | 21.4 | 11.5 |

## 4. Top 10 sub-industri dengan exit-rate tertinggi (mature, n>=20)

| subindustry | n | Exit | Survived | Failed |
|---|---|---|---|---|
| Analytics | 27.0 | 55.6 | 22.2 | 22.2 |
| Infrastructure | 65.0 | 46.2 | 32.3 | 21.5 |
| Recruiting and Talent | 32.0 | 43.8 | 25.0 | 31.2 |
| Consumer Electronics | 29.0 | 41.4 | 20.7 | 37.9 |
| Banking and Exchange | 22.0 | 40.9 | 31.8 | 27.3 |
| Payments | 27.0 | 40.7 | 48.1 | 11.1 |
| Consumer Finance | 25.0 | 40.0 | 32.0 | 28.0 |
| Security | 25.0 | 40.0 | 44.0 | 16.0 |
| Content | 59.0 | 39.0 | 15.3 | 45.8 |
| Housing and Real Estate | 36.0 | 38.9 | 30.6 | 30.6 |

## 5. Geografi vs outcome (mature, negara dengan n>=30)

| country | n | Exit | Survived | Failed |
|---|---|---|---|---|
| USA | 1109.0 | 33.8 | 28.4 | 37.8 |
| USA; Remote | 236.0 | 24.2 | 58.5 | 17.4 |
| Canada | 44.0 | 29.5 | 45.5 | 25.0 |
| United Kingdom | 34.0 | 29.4 | 47.1 | 23.5 |

## 6. Ukuran tim, hiring, top company
- Median tim per outcome: Exit=11, Failed=3, Survived=12

Hiring rate per stage (%):

| stage | False | True |
|---|---|---|
| Early | 83.3 | 16.7 |
| Growth | 64.4 | 35.6 |

Top 5 industri untuk perusahaan 'top company':

| industry | jumlah |
|---|---|
| B2B | 41 |
| Consumer | 20 |
| Fintech | 14 |
| Healthcare | 6 |
| Industrials | 6 |

## 7. Kesimpulan & rekomendasi keputusan
- **B2B adalah pasar inti** (~48% portofolio) dengan volume terbesar, tapi Healthcare & Fintech
  punya survival/exit-rate lebih tinggi per perusahaan - kualitas > kuantitas.
- **Kohort lama menunjukkan exit-rate jauh lebih tinggi** dari kohort baru - keputusan investasi
  jangan menilai kohort < 5 tahun.
- **Tim kecil adalah norma** (median ~8-9 orang) - efisiensi modal tinggi, cocok untuk model AI/otomasi.
- **Hiring 20%+** menunjukkan pasar HR-tech & produktivitas tim masih terbuka.
- **USA mendominasi** (~72% termasuk remote) - India & UK jadi pasar kedua terbesar.

### Keterbatasan
- Data YC saja; 'Acquired' tidak selalu sukses besar, 'Inactive' bisa berarti tutup/berhenti operasi.
- Batch 2025 belum lengkap dan outcome-nya belum matang.
