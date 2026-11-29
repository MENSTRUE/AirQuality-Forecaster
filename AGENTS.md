# AGENTS — operational engineering contract / Day 45

## Prioritas sumber
1. Implementasi `backend/main.py`, `frontend/src/main.jsx`, notebook dan laporan JSON yang sudah dikomit; 2. sumber dataset asli + izin; 3. dokumentasi; 4. asumsi manusia/AI. Jangan menimpa bukti dengan dugaan.

## Invariant
- Pertahankan folder akar: README, AGENTS, LICENSE, .gitignore, .env.example, notebooks/, models/, reports/, assets/, backend/, frontend/, docs/, scripts/. Jangan membuat `datasets/`.
- Jangan commit raw dataset, kredensial, file `.env`, cache, atau checkpoint yang lisensinya belum jelas.
- Checkpoint `models/forecast_model.joblib` adalah artefak penelitian, bukan file sementara. Sebelum penggantian: hash, baseline metrik, backup, versi dan perintah rollback.
- Fitur inferensi dalam urutan tepat `station, lag24, lag48, lag72, lag168, hour_sin, hour_cos, doy_sin, doy_cos`. Target adalah 24 jam sesudah `origin_utc`. Waktu target untuk kalender harus `Asia/Jakarta`.
- Dua node pertama CAMS/gridded, sebelas lainnya OpenAQ. Jangan mengklaim 13 sensor fisik.
- Sumber temporal R00; jangan gabungkan skenario R01/R02/R08 menjadi sampel observasi bebas.
- Train/validation/test harus kronologis; jangan fit preprocessing pada val/test atau memakai `X_true` tersembunyi dan cuaca masa depan.
- Nilai test agregat bukan validasi sensor independen; hasil uji eksternal BELUM tersedia.

## Coding dan QA
- Backend FastAPI: pertahankan validasi waktu UTC per jam, nonnegativity, tidak mengeksekusi data pengguna, CORS localhost; uji `/health`, `/stations`, `/metrics`, `/forecast`.
- Frontend: raw input manual dan sparkline ilustratif harus selalu diberi label jujur. Jangan tambahkan gambar fiktif sebagai evidence.
- Gunakan `python scripts/smoke_test.py` setelah API menyala; cek build `npm ci && npm run build`.
- Setiap perubahan kontrak input perlu pembaruan backend, frontend, notebook contract, README/model card, dan test.
- Dokumentasi Bahasa Indonesia utama + versi Inggris setara pada docs/en. Semua tautan internal dan gambar harus valid.
- Sebelum mengganti kode/data/model: `git diff`, catat alasan, reproduksi/perubahan metrik, dan rollback plan.
- Jangan mendeklarasikan production-ready, deploy, benchmark eksternal, ataupun restore bersih tanpa bukti.

## Before / Now / Next
Before: dataset R00 dan training Kaggle. Now: checkpoint + API/UI lokal + artifacts; tidak ada sensor live. Next: restore bersih, provenance upstream, observasional eksternal, integrasi data yang berizin.

## Definition of done
Klaim mempunyai evidence file; tidak ada sekret di staged files; command sesuai OS; model hash terdokumentasi; README/docs id/en sinkron; QA file/link PASS; fitur ditandai implemented/tested/unverified/planned; staging direview sebelum commit. Dilarang mengubah file penelitian untuk membuat klaim tampak lebih bagus.
