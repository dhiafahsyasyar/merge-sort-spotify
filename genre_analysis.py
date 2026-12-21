"Analisis popularity lagu berdasarkan genre."

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Folder untuk menyimpan hasil analisis
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)


def analyze_genres(df, top_n=15):
    """
    Mengelompokkan lagu berdasarkan genre dan menghitung
    jumlah lagu, rata-rata popularity, popularity tertinggi,
    serta rata-rata tempo setiap genre.
    """

    # Menghitung data untuk setiap genre
    summary = (
        df.groupby("track_genre", as_index=False)
        .agg(
            jumlah_track=("track_name", "count"),
            rata_rata_popularity=("popularity", "mean"),
            max_popularity=("popularity", "max"),
            rata_rata_tempo=("tempo", "mean"),
        )
        .sort_values(
            by="rata_rata_popularity",
            ascending=False
        )
        .reset_index(drop=True)
    )

    # Membulatkan hasil rata-rata menjadi 2 angka desimal
    summary["rata_rata_popularity"] = summary["rata_rata_popularity"].round(2)
    summary["rata_rata_tempo"] = summary["rata_rata_tempo"].round(2)

    # Menyimpan hasil analisis ke file CSV
    summary.to_csv(
        OUTPUT_DIR / "analisis_distribusi_genre.csv",
        index=False
    )

    # Mengambil 15 genre dengan popularity tertinggi
    top_genres = summary.head(top_n).iloc[::-1]

    # Membuat grafik popularity berdasarkan genre
    plt.figure(figsize=(10, 6))
    plt.barh(
        top_genres["track_genre"],
        top_genres["rata_rata_popularity"],
        color="#1DB954"
    )

    plt.xlabel("Rata-rata Popularity")
    plt.ylabel("Genre")
    plt.title(f"Top {top_n} Genre dengan Popularity Tertinggi")
    plt.grid(axis="x", alpha=0.3)
    plt.tight_layout()

    # Menyimpan grafik
    plt.savefig(
        OUTPUT_DIR / "grafik_popularity_genre.png",
        dpi=200
    )
    plt.close()

    return summary