# Analisa Data Bisnis Startup (YC) - 5000 Perusahaan

Sumber data: `yc_startups_5000.csv` (5000 baris, 25 kolom), di-scrape dari API publik yc-oss
(mirror data perusahaan Y Combinator). Rentang batch: 2005-2025.

## 1. Gambaran umum
- Median ukuran tim: **9.0 orang**
- Perusahaan sedang hiring: **20.9%**
- Status Active: **60.0%**
- Top company (exit/scale besar): **91**

## 2. Industri teratas
- **B2B** - 2418.0 perusahaan (48.4%)
- **Consumer** - 807.0 perusahaan (16.1%)
- **Healthcare** - 608.0 perusahaan (12.2%)
- **Fintech** - 571.0 perusahaan (11.4%)
- **Industrials** - 291.0 perusahaan (5.8%)

## 3. Negara teratas
- **USA** - 2794.0 perusahaan (57.2%)
- **USA; Remote** - 769.0 perusahaan (15.7%)
- **India** - 178.0 perusahaan (3.6%)
- **United Kingdom** - 138.0 perusahaan (2.8%)
- **Canada** - 107.0 perusahaan (2.2%)

## 4. Keputusan bisnis yang direkomendasikan

1. **Masuk ke sektor dengan volume tinggi** (industri teratas di atas) karena di sana ada
   talent pool, investor, dan ekosistem mitra yang sudah terbentuk - lebih cepat go-to-market.
2. **Targetkan pasar B2B teknologi** - mayoritas portofolio adalah perusahaan software/AI/B2B,
   artinya permintaan solusi otomasi & produktivitas tinggi.
3. **Bangun tim ramping lalu scale** - median tim hanya 9.0 orang; efisiensi tim
   kecil berbasis AI/otomasi adalah pola yang terbukti.
4. **Prioritaskan talenta** - 20.9% sedang hiring, jadi produk/HR-tech untuk hiring
   punya pasar yang jelas.
5. **Geo-fokus di kota dengan konsentrasi startup tertinggi** (lihat tabel negara) untuk
   akses jaringan, lalu ekspansi.
6. **Manfaatkan stage Early** - mayoritas di fase awal, cocok untuk positioning produk
   sebagai alat pertumbuhan startup (ongkos akuisisi pelanggan lebih rendah).

## 5. Catatan keterbatasan
- Data YC bukan seluruh dunia startup, tapi sampel representatif ekosistem teknologi.
- Kolom `team_size` sebagian kosong (`NA`), sehingga median dihitung dari yang tersedia.
- Untuk keputusan investasi serius, padukan dengan data revenue/funding dari sumber lain.
