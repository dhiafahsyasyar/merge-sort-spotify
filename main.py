"Program utama Spotify Tracks Merge Sort Analyzer."
from pathlib import Path
import time
import pandas as pd

from spotify_data import load_spotify_dataset, DISPLAY_COLUMNS
from merge_sort import iterative_merge_sort, recursive_merge_sort
from benchmark import run_benchmark, save_benchmark_plot
from genre_analysis import analyze_genres

DATASET_PATH = Path("dataset/spotify-tracks-dataset-detailed.csv")
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)


def menu_info_dataset(df, removed):
    print("\n=== INFORMASI DATASET ===")
    print(f"Total baris valid      : {len(df):,}")
    print(f"Baris dibuang (invalid): {removed:,}")
    print(f"Jumlah genre unik      : {df['track_genre'].nunique():,}")
    print("\nContoh 5 data pertama (setelah diacak seed=42):")
    print(df[DISPLAY_COLUMNS].head(5).to_string(index=False))


def menu_sorting(records):
    print("\n=== PENGURUTAN DATA (MERGE SORT) ===")
    print("1. Iterative Merge Sort (Bottom-Up)")
    print("2. Recursive Merge Sort (Top-Down)")
    algo_choice = input("Pilih algoritma (1/2): ").strip()

    if algo_choice not in {"1", "2"}:
        print("Pilihan algoritma tidak valid.")
        return

    try:
        size = int(input(f"Masukkan ukuran input (1 - {len(records)}): ").strip())
    except ValueError:
        print("Ukuran input harus berupa angka.")
        return

    if size < 1 or size > len(records):
        print(f"Ukuran input harus di antara 1 sampai {len(records)}.")
        return

    sample = [r.copy() for r in records[:size]]

    if algo_choice == "1":
        algo_name = "Iterative Merge Sort"
        output_file = OUTPUT_DIR / "hasil_iterative.csv"
        start = time.perf_counter()
        sorted_data = iterative_merge_sort(sample)
        elapsed_ms = (time.perf_counter() - start) * 1000
    else:
        algo_name = "Recursive Merge Sort"
        output_file = OUTPUT_DIR / "hasil_recursive.csv"
        start = time.perf_counter()
        sorted_data = recursive_merge_sort(sample)
        elapsed_ms = (time.perf_counter() - start) * 1000

    result_df = pd.DataFrame(sorted_data)
    cols_to_save = DISPLAY_COLUMNS + ["_original_order"]
    result_df[cols_to_save].to_csv(output_file, index=False)

    print(f"\nSelesai mengurutkan {size:,} data menggunakan {algo_name}.")
    print(f"Waktu eksekusi: {elapsed_ms:.4f} ms")
    print(f"Hasil disimpan di: {output_file}")
    print("\n10 Lagu Teratas (Popularity tertinggi, Tempo terendah):")
    print(result_df[DISPLAY_COLUMNS].head(10).to_string(index=False))


def menu_benchmark(records):
    print("\n=== BENCHMARK ITERATIVE VS RECURSIVE ===")
    default_sizes = "100, 500, 1000, 5000, 10000"
    raw_sizes = input(f"Masukkan daftar ukuran input pisahkan koma [default: {default_sizes}]: ").strip()
    if not raw_sizes:
        raw_sizes = default_sizes

    try:
        input_sizes = [int(x.strip()) for x in raw_sizes.split(",") if x.strip()]
    except ValueError:
        print("Format ukuran input tidak valid.")
        return

    raw_rep = input("Jumlah pengulangan per ukuran [default: 3]: ").strip()
    repetitions = int(raw_rep) if raw_rep.isdigit() and int(raw_rep) > 0 else 3

    print("\nMenjalankan benchmark, mohon tunggu...")
    result_df = run_benchmark(records, input_sizes, repetitions=repetitions)
    save_benchmark_plot(result_df)

    print("\nHasil Perbandingan Running Time:")
    print(result_df.to_string(index=False))
    print("\nFile CSV dan grafik berhasil disimpan di folder 'output/'.")


def menu_genre(df):
    print("\n=== ANALISIS GENRE ===")
    summary = analyze_genres(df, top_n=15)
    print("Top 10 Genre Berdasarkan Rata-rata Popularity:")
    print(summary.head(10).to_string(index=False))
    print("\nFile 'analisis_distribusi_genre.csv' dan 'grafik_popularity_genre.png' disimpan di folder 'output/'.")


def main():
    try:
        df, removed = load_spotify_dataset(DATASET_PATH)
    except Exception as err:
        print(f"Gagal memuat dataset: {err}")
        return

    records = df.to_dict(orient="records")

    while True:
        print("\n" + "=" * 45)
        print("  SPOTIFY TRACKS MERGE SORT ANALYZER")
        print("=" * 45)
        print("1. Informasi dataset")
        print("2. Jalankan Merge Sort (Iterative / Recursive)")
        print("3. Benchmark kedua algoritma")
        print("4. Analisis genre")
        print("5. Keluar")

        choice = input("Pilih menu (1-5): ").strip()

        if choice == "1":
            menu_info_dataset(df, removed)
        elif choice == "2":
            menu_sorting(records)
        elif choice == "3":
            menu_benchmark(records)
        elif choice == "4":
            menu_genre(df)
        elif choice == "5":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid, silakan masukkan angka 1-5.")


if __name__ == "__main__":
    main()
