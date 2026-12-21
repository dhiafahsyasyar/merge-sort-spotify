# Spotify Tracks Merge Sort Analyzer

Proyek Tugas Besar Analisis Kompleksitas Algoritma.

## Aturan pengurutan
1. `popularity` descending (terbesar ke terkecil).
2. Jika `popularity` sama, `tempo` ascending (terkecil ke terbesar).
3. Jika kedua kunci sama, merge mempertahankan urutan relatif data.

## Algoritma
- Iterative Merge Sort (Bottom-Up).
- Recursive Merge Sort (Top-Down).

Keduanya memiliki kompleksitas waktu teoritis `O(n log n)` dan kebutuhan ruang tambahan `O(n)` pada implementasi ini.

## Struktur folder
```text
Spotify_Merge_Sort_Python/
├── dataset/
│   └── spotify-tracks-dataset-detailed.csv
├── output/
├── main.py
├── merge_sort.py
├── spotify_data.py
├── benchmark.py
├── genre_analysis.py
└── requirements.txt
```

## Cara menjalankan
1. Install Python 3.
2. Simpan CSV dataset di `dataset/spotify-tracks-dataset-detailed.csv`.
3. Buka terminal di folder proyek.
4. Jalankan:
   ```bash
   python -m pip install -r requirements.txt
   python main.py
   ```

## Fitur aplikasi
1. Informasi dataset.
2. Pilih algoritma iteratif atau rekursif dan tentukan input size.
3. Benchmark kedua algoritma pada beberapa ukuran input.
4. Analisis genre.

## File output
- `hasil_iterative.csv`
- `hasil_recursive.csv`
- `perbandingan_running_time.csv`
- `grafik_running_time.png`
- `grafik_running_time_loglog.png`
- `analisis_distribusi_genre.csv`
- `grafik_popularity_genre.png`

## Penyiapan data
- Baris dengan nilai wajib kosong atau tempo 0 dibuang.
- Data diacak dengan seed 42 sebelum diambil sampelnya.

## Catatan benchmark
- Kedua algoritma menerima sampel awal yang sama untuk setiap ukuran input.
- Waktu penyalinan list tidak dimasukkan dalam timer.
- Waktu dilaporkan sebagai rata-rata dari jumlah pengulangan yang dipilih.
- Hasil waktu dapat berbeda antarperangkat dan kondisi sistem.
- Untuk perbandingan yang adil, jalankan pengujian pada perangkat dan kondisi yang sama.
