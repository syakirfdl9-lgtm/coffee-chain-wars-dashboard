import pandas as pd

# 1. Memuat dataset mentah
df = pd.read_csv("data/indonesia_coffee_chain_wars_enriched_2026.csv")

print("=== 1. AUDIT STRUKTUR & KUALITAS DATA ===")
print(f"Jumlah Baris : {df.shape[0]:,}")
print(f"Jumlah Kolom : {df.shape[1]}")
print(f"Total Missing Values : {df.isnull().sum().sum()}")
print(f"Merek Kopi ({df['coffee_brand'].nunique()}): {sorted(df['coffee_brand'].unique().tolist())}")
print(f"Kota Lokasi ({df['city_location'].nunique()}): {sorted(df['city_location'].unique().tolist())}")

print("\n=== 2. RINGKASAN METRIK PERTANYAAN 1 (HARGA, DISKON & MARGIN) ===")
q1 = df.groupby("coffee_brand").agg(
    jumlah_gerai=("store_transaction_id", "count"),
    rata_diskon_pct=("discount_voucher_pct", "mean"),
    rata_harga_bersih=("net_discounted_price_idr", "mean"),
    rata_cup_harian=("daily_cups_sold", "mean"),
    rata_margin_pct=("outlet_operating_margin_estimate_pct", "mean")
).round(2)
print(q1.to_string())

print("\n=== 3. RINGKASAN METRIK PERTANYAAN 2 (TOP 5 KOTA BERDASARKAN RATA-RATA OMZET) ===")
q2 = df.groupby("city_location").agg(
    total_gerai=("store_transaction_id", "count"),
    rata_omzet_harian=("daily_revenue_estimate_idr", "mean"),
    rata_kompetitor_500m=("competitor_density_500m", "mean"),
    rata_risiko_kanibalisasi=("cannibalization_risk_index", "mean")
).sort_values(by="rata_omzet_harian", ascending=False).head(5).round(2)
print(q2.to_string())

print("\n=== 4. RINGKASAN METRIK PERTANYAAN 3 (DURASI KUNJUNGAN PER FORMAT GERAI) ===")
q3 = df.groupby("store_format")[["dwell_time_minutes", "dwell_time_to_spend_ratio"]].mean().round(2)
print(q3.to_string())

print("\n=== 5. RINGKASAN METRIK PERTANYAAN 4 (LOYALITAS VS PEMICU CHURN) ===")
q4 = pd.crosstab(df["customer_brand_loyalty_tier"], df["primary_brand_switch_driver"])
print(q4.to_string())