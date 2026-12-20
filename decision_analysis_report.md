# Decision-Grade Analysis - 5000 Startup (YC)

## 1. Uji signifikansi: apakah industri mempengaruhi outcome?
- Chi-square = 251.0, dof = 16, p-value = 0.0000 -> **BERBEDA signifikan** (alpha 0.05)
- Artinya perbedaan exit/fail antar industri BUKAN kebetulan sampel.

## 2. Exit-rate per industri dengan 95% confidence interval (kohort <= 2018, n>=30)
CI yang tidak saling tumpang tindih = perbedaan nyata secara statistik.

| industry | n | exit% | CI_bawah | CI_atas |
|---|---|---|---|---|
| B2B | 665.0 | 35.2 | 31.7 | 38.9 |
| Education | 43.0 | 34.9 | 22.4 | 49.8 |
| Real Estate and Construction | 49.0 | 34.7 | 22.9 | 48.7 |
| Fintech | 128.0 | 34.4 | 26.7 | 43.0 |
| Consumer | 457.0 | 28.0 | 24.1 | 32.3 |
| Healthcare | 196.0 | 19.9 | 14.9 | 26.0 |
| Industrials | 97.0 | 19.6 | 12.9 | 28.6 |

## 3. Risk-reward matrix per industri

| industry | exit% | failed% | survived% | posisi |
|---|---|---|---|---|
| B2B | 35.2 | 30.5 | 34.3 | HIGH-RISK HIGH-REWARD |
| Education | 34.9 | 18.6 | 46.5 | GOLDEN (reward tinggi, risiko rendah) |
| Real Estate and Construction | 34.7 | 32.7 | 32.7 | HIGH-RISK HIGH-REWARD |
| Fintech | 34.4 | 23.4 | 42.2 | GOLDEN (reward tinggi, risiko rendah) |
| Consumer | 28.0 | 48.1 | 23.9 | HINDARI |
| Healthcare | 19.9 | 28.1 | 52.0 | STABLE (tumbuh pelan tapi aman) |
| Industrials | 19.6 | 33.0 | 47.4 | STABLE (tumbuh pelan tapi aman) |

## 4. Survival curve per kohort
Cara baca: makin tua kohort, makin banyak yang sudah keluar (exit/gagal) dari status Active.

| cohort | n | survived% | exit% | failed% |
|---|---|---|---|---|
| 2005-2010 | 206.0 | 10.7 | 38.3 | 51.0 |
| 2011-2015 | 719.0 | 30.3 | 35.5 | 34.2 |
| 2016-2020 | 1548.0 | 53.0 | 20.0 | 26.9 |
| 2021-2025 | 2527.0 | 76.7 | 9.4 | 13.9 |

## 5. Ukuran tim vs outcome
- Median tim: Exit=11, Failed=3, Survived=12
- Rata-rata tim: Exit=93.7, Failed=9.5, Survived=68.7
- Insight: perusahaan gagal punya median tim jauh lebih kecil (solo/super-lean) -
  tim kecil yang tidak bisa tumbuh adalah sinyal risiko terbesar.

## 6. Decision matrix - rekomendasi aksi
| Keputusan | Bukti statistik | Aksi |
|---|---|---|
| Sektor mana yang dipertimbangkan? | Industri vs outcome signifikan | Prioritaskan Golden/High-reward, hindari 'HINDARI' |
| Kapan menilai startup? | Exit-rate kohort muda jauh lebih rendah | Jangan menilai outcome < 5 tahun |
| Sinyal risiko tim? | Median tim Failed paling kecil | Tim kecil tanpa pertumbuhan = red flag |
| Sub-sektor target? | Analytics/Infrastructure exit tertinggi | Fokus produk data & infra |
| Geografi awal? | USA dominan, USA/Remote survive tertinggi | Mulai USA, remote-first |

### Keterbatasan analitik
- Chi-square menguji asosiasi, bukan sebab-akibat.
- Status 'Inactive' bukan selalu gagal finansial (bisa berhenti/zombie).
- n kecil di beberapa industri membuat CI lebar - interpretasi hati-hati.
