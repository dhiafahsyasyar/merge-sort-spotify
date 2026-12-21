"""Benchmark dan visualisasi running time."""
from pathlib import Path
import time
import pandas as pd
import matplotlib.pyplot as plt
from merge_sort import iterative_merge_sort, recursive_merge_sort

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)


def run_benchmark(records, input_sizes, repetitions=3):
    """
    Mengukur waktu sorting untuk kedua algoritma.
    Setiap algoritma menerima sampel awal yang sama.
    Penyalinan list dilakukan sebelum timer dimulai.
    """
    rows = []
    total = len(records)

    for size in input_sizes:
        if size < 1:
            continue
        if size > total:
            print(f"Ukuran {size} dilewati karena data valid hanya {total} baris.")
            continue

        # Gunakan sampel deterministik agar pengujian dapat diulang.
        sample = records[:size]
        iterative_runs = []
        recursive_runs = []

        # Pemanasan tidak dimasukkan ke hasil pengukuran.
        iterative_merge_sort(sample[:min(size, 100)])
        recursive_merge_sort(sample[:min(size, 100)])

        for _ in range(repetitions):
            iterative_input = sample.copy()
            start = time.perf_counter()
            iterative_result = iterative_merge_sort(iterative_input)
            iterative_runs.append(time.perf_counter() - start)

            recursive_input = sample.copy()
            start = time.perf_counter()
            recursive_result = recursive_merge_sort(recursive_input)
            recursive_runs.append(time.perf_counter() - start)

            # Validasi hasil kedua algoritma pada setiap pengulangan.
            if [(x["popularity"], x["tempo"]) for x in iterative_result] != [
                (x["popularity"], x["tempo"]) for x in recursive_result
            ]:
                raise AssertionError("Hasil kedua algoritma tidak sama.")

        rows.append({
            "input_size": size,
            "iterative_time_ms": (sum(iterative_runs) / repetitions) * 1000,
            "recursive_time_ms": (sum(recursive_runs) / repetitions) * 1000,
            "repetitions": repetitions
        })

    result = pd.DataFrame(rows)
    output_path = OUTPUT_DIR / "perbandingan_running_time.csv"
    result.to_csv(output_path, index=False)
    return result


def save_benchmark_plot(result):
    if result.empty:
        print("Tidak ada hasil untuk dibuat grafik.")
        return

    plt.figure(figsize=(9, 5.5))
    plt.plot(result["input_size"], result["iterative_time_ms"],
             marker="o", label="Iterative Merge Sort")
    plt.plot(result["input_size"], result["recursive_time_ms"],
             marker="s", label="Recursive Merge Sort")
    plt.xlabel("Input size (jumlah track)")
    plt.ylabel("Rata-rata running time (milidetik)")
    plt.title("Perbandingan Running Time Merge Sort")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "grafik_running_time.png", dpi=200)
    plt.close()

    # Grafik log-log membantu melihat pola pertumbuhan ketika ukuran input bervariasi.
    if len(result) >= 2:
        plt.figure(figsize=(9, 5.5))
        plt.loglog(result["input_size"], result["iterative_time_ms"],
                   marker="o", label="Iterative Merge Sort")
        plt.loglog(result["input_size"], result["recursive_time_ms"],
                   marker="s", label="Recursive Merge Sort")
        plt.xlabel("Input size (skala log)")
        plt.ylabel("Running time (ms, skala log)")
        plt.title("Grafik Log-Log Running Time Merge Sort")
        plt.grid(True, which="both", alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(OUTPUT_DIR / "grafik_running_time_loglog.png", dpi=200)
        plt.close()
