"""Pemuatan dan validasi dataset Spotify."""
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = ["track_name", "popularity", "tempo", "track_genre"]
DISPLAY_COLUMNS = ["track_name", "artists", "popularity", "tempo", "track_genre"]
RANDOM_SEED = 42


def load_spotify_dataset(csv_path):
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(
            f"File dataset tidak ditemukan: {path}\n"
            "Simpan CSV sebagai dataset/spotify-tracks-dataset-detailed.csv."
        )

    df = pd.read_csv(path)
    # Rapikan spasi pada nama kolom, tetapi jangan mengubah nama kolom lain.
    df.columns = [str(col).strip() for col in df.columns]

    missing = [col for col in DISPLAY_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(
            "Kolom wajib tidak ditemukan: " + ", ".join(missing) +
            "\nKolom yang tersedia: " + ", ".join(df.columns)
        )

    df = df.copy()
    df["popularity"] = pd.to_numeric(df["popularity"], errors="coerce")
    df["tempo"] = pd.to_numeric(df["tempo"], errors="coerce")

    before = len(df)
    df = df.dropna(subset=REQUIRED_COLUMNS)
    # Tempo 0 berarti tempo tidak terdeteksi, sehingga tidak dipakai.
    df = df[df["tempo"] > 0]
    removed = before - len(df)

    # CSV tersusun per genre (1000 baris per genre). Data diacak dengan seed
    # tetap agar sampel n baris pertama mewakili banyak genre dan dapat diulang.
    df = df.sample(frac=1, random_state=RANDOM_SEED).reset_index(drop=True)

    # Tambahkan nomor urut asli untuk membantu pemeriksaan kestabilan.
    df["_original_order"] = range(len(df))
    return df, removed
