# Limitations, risiko, dan klaim yang diperbolehkan

**Boleh diklaim:** demo lokal prediksi titik 24h; model HGB dilatih dan dievaluasi secara kronologis pada data campuran OpenAQ/CAMS; held-out RMSE 20.4284 µg/m³ vs persistence 22.8105 pada sampel lengkap.

**Dilarang diklaim:** 13 stasiun sensor nyata, estimasi AQI resmi, akurasi pada semua Jakarta, prakiraan per jam untuk 24 jam, sensor live, model terkalibrasi, uji lapangan eksternal, public production deployment, kemampuan menangani event ekstrem, atau data R01–R08 sudah dipakai training.

- **Campuran sumber:** 88,64% test CAMS; per-node OpenAQ hanya 1.356 contoh. Tidak ada validasi independen site.
- **Missingness:** hanya target + seluruh lag teramati; bias seleksi kemungkinan besar; coverage matriks R00 31,8%.
- **Domain shift:** input manual dapat berbeda dari training bahkan jika numerik masuk rentang API.
- **Data leakage:** split target chronological dan riwayat historis mencegah future-target leakage menurut source; cross-station dependency/dedup dan provenance sumber belum sepenuhnya diaudit.
- **Reliability:** tanpa prediction interval dan uncertainty calibration; extreme events tidak dievaluasi khusus.
- **Security:** tanpa auth/rate limit; `joblib.load` hanya dari sumber tepercaya; default localhost lebih aman daripada publik.
- **Reproducibility:** Python 3.13 Kaggle vs 3.11 lokal, model portability belum diverifikasi mesin bersih.
- **Licensing:** kode MIT tidak memberi izin otomatis atas dataset pihak ketiga atau bobot derivatif untuk semua keperluan.

Roadmap P0: checksum + backup kedua + clean restore test + provenance upstream. P1: uji observasional out-of-time/site-disjoint, model monitoring, input quality gates. P2: opsi live provider berizin, UI grafik berbasis data nyata, pipeline deployment security bila memang diperlukan.
