# Dataset card — Greater Jakarta Hourly PM2.5 / R00

| Elemen | Kondisi berbukti |
|---|---|
| Penyusun paket | TALON / Alfan Presekal, Universitas Indonesia (menurut README dataset asli) |
| Sumber dasar | OpenAQ (11 node observasi), CAMS (2 node gridded), ERA5, NASA FIRMS untuk konteks paket |
| Rujukan kandidat | https://zenodo.org/records/22184702 — **identitas canonical perlu verifikasi penerbit** |
| Input Kaggle pada run | `/kaggle/input/datasets/loliwibu/airquality-forecaster-dataset` |
| Skenario digunakan | `JKT_HOURLY_R00` / `R00_natural`; R01–R08 tidak dicampur |
| Rentang | 2022-08-04 00:00 sampai 2026-08-12 23:00 UTC |
| Resolusi | Jam; `X_obs` float32 (13, 35.280), `obs_mask` bool |
| Unit & label | PM2.5 µg/m³; target observasi yang tersedia; bukan kelas |
| Nilai tersedia | 145.849 sel (31,80% matriks); angka ini **bukan jumlah sampel model** |
| Baris model selesai filter | 88.538 train, 25.068 validation, 11.940 held-out test |
| Lisensi paket | README sumber menyatakan CC BY 4.0 dengan kewajiban atribusi upstream; belum audit legal penuh pada mirror |
| SHA-256 ZIP dataset mentah | Belum tersedia; hitung lokal, jangan invent |
| Tanggal akses/versi lengkap | Belum diverifikasi; pelacakan run pada 2026-11-24 tidak sama dengan tanggal unduh |
| Backup kedua | Belum diverifikasi |

## Lokasi kerja yang pernah tercatat
- Arsip sumber lokal: `D:\porto\100 day\Environment_Datasets\_Day41_45_downloads\Jakarta_PM25_Observed_2022_2026_data.zip`.
- Dataset paket Kaggle siap upload: `D:\porto\100 day\Environment_Datasets\Day45_AirQuality_Forecaster\Day45_Jakarta_PM25_OpenAQ_Observed_Kaggle.zip`.
- Kaggle input **yang tercatat sebagai digunakan notebook aktual** adalah `loliwibu/airquality-forecaster-dataset` dan memuat folder `from_downloads_jakarta_pm25_f5510e361e4a`. Paket lokal yang dibuat kemudian tidak otomatis membuktikan bahwa notebook yang lalu memakai paket baru tersebut.
- Dataset mentah bukan isi repository ini; jangan commit ke Git atau menyerahkan ulang tanpa pemeriksaan hak/atribusi.

## Label, filter dan leakage
Unit satuan adalah **nilai konsentrasi regresi**. Kombinasi `obs_mask & isfinite(X_obs)` mengontrol observasi. Negatif di luar valid, missing dibiarkan NaN; hanya contoh dengan target + lags 24/48/72/168 jam tersedia yang masuk. Kalender target diketahui di masa depan sehingga boleh digunakan; `X_true` dan pengukuran cuaca masa depan tidak digunakan. Split memakai timestamp target, tidak acak. Tidak ada bukti bahwa sumber-spasial independen, duplikat lintas sumber tidak pernah terjadi, atau data representatif semua Jakarta.

**Split:** target index `[0,24696)` train, `[24696,29988)` val, `[29988,35280)` test. Dua node CAMS tersedia hampir sepanjang periode; banyak node OpenAQ berhenti sebelum test; menghasilkan ketidakseimbangan kuat. Periksa `reports/dataset_audit.json` dan `reports/forecast_design.json`.

## Cara mendapat kembali
1. Cari arsip lokal pada `Environment_Datasets`; catat `Get-FileHash -Algorithm SHA256` dan ukuran.
2. Cari backup versi yang sudah diverifikasi di disk/cloud kedua (belum diketahui lokasinya).
3. Gunakan input Kaggle dan izin aksesnya; URL halaman user/dataset harus dikonfirmasi secara manual, jangan menebak versi.
4. Bila hilang, unduh lagi dari sumber publisher yang telah dikonfirmasi serta dokumentasikan hash dan atribusi. Jangan mengandalkan file `.joblib` untuk memperoleh data asli.

## Pelacakan dataset lanjutan
Tambahkan registry berisi tanggal, hash ZIP, SHA file `data.npz`, nama/revisi canonical publisher, lisensi spesifik upstream, backup kedua, dan hasil pengujian restore. **Status provenance: PARTIAL / NOT FULLY VERIFIED.**
