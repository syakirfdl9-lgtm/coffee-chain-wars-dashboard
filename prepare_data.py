import pandas as pd

# Kamus koordinat Latitude, Longitude, dan Pulau untuk 16 kota dalam dataset
CITY_GEO_MAP = {
    "Bali Badung": (-8.6500, 115.1667, "Bali & Nusa Tenggara"),
    "Bandung": (-6.9175, 107.6191, "Jawa"),
    "Batam": (1.0456, 104.0305, "Sumatera & Kepri"),
    "Bekasi": (-6.2383, 106.9756, "Jabodetabek"),
    "Depok": (-6.4025, 106.7942, "Jabodetabek"),
    "Jakarta Barat": (-6.1674, 106.7637, "Jabodetabek"),
    "Jakarta Pusat": (-6.1862, 106.8341, "Jabodetabek"),
    "Jakarta Selatan": (-6.2615, 106.8106, "Jabodetabek"),
    "Makassar": (-5.1477, 119.4327, "Sulawesi"),
    "Malang": (-7.9666, 112.6326, "Jawa"),
    "Medan": (3.5952, 98.6722, "Sumatera & Kepri"),
    "Palembang": (-2.9761, 104.7754, "Sumatera & Kepri"),
    "Semarang": (-6.9932, 110.4203, "Jawa"),
    "Surabaya": (-7.2575, 112.7521, "Jawa"),
    "Tangerang Selatan": (-6.2886, 106.7179, "Jabodetabek"),
    "Yogyakarta": (-7.7956, 110.3695, "Jawa"),
}


def build_enriched_dataset():
    input_path = "data/indonesia_coffee_chain_wars_enriched_2026.csv"
    output_path = "data/coffee_wars_clean.parquet"

    df = pd.read_csv(input_path)

    # Tambahkan kolom latitude, longitude, dan wilayah_region
    df["latitude"] = df["city_location"].map(lambda c: CITY_GEO_MAP[c][0])
    df["longitude"] = df["city_location"].map(lambda c: CITY_GEO_MAP[c][1])
    df["region_group"] = df["city_location"].map(lambda c: CITY_GEO_MAP[c][2])

    # Validasi hasil pemetaan
    missing_geo = df[["latitude", "longitude", "region_group"]].isnull().sum().sum()
    assert missing_geo == 0, f"Ditemukan {missing_geo} nilai koordinat kosong!"

    # Simpan dalam format Parquet terkompresi agar ringan untuk Streamlit Cloud
    df.to_parquet(output_path, index=False)
    print(f"Berhasil menyimpan {len(df):,} baris data terenkripsi geospasial ke '{output_path}'.")
    print(f"Total kolom saat ini: {df.shape[1]} kolom (termasuk latitude, longitude, region_group).")


if __name__ == "__main__":
    build_enriched_dataset()