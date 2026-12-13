import streamlit as st

# Palet warna identitas industri kopi (Modern Coffeehouse Palette)
COFFEE_PALETTE = {
    "espresso_dark": "#3C2A21",     # Teks utama & judul
    "roasted_brown": "#6F4E37",     # Warna primer / aksen utama
    "caramel_gold": "#D4A373",      # Sorotan / aksen sekunder
    "mocha_medium": "#9C6644",      # Elemen pendukung
    "cream_latte": "#FAF3E0",       # Latar kartu KPI & sidebar
    "warm_paper": "#FFFDF9",        # Latar area plot grafik
    "grid_line": "#EDE0D4",         # Garis grid halus (anti-chartjunk)
    "sage_positive": "#386641",     # Indikator positif / margin tinggi
    "terracotta_risk": "#BC4749",   # Indikator risiko churn / kanibalisasi
}

# Pemetaan warna konsisten untuk 5 merek kedai kopi
BRAND_COLORS = {
    "Tomoro Coffee": "#E07A5F",     # Terracotta Orange
    "Kopi Kenangan": "#6F4E37",     # Roasted Coffee Brown
    "Fore Coffee": "#386641",       # Forest Matcha Green
    "Point Coffee": "#2A6F97",      # Steel Blue
    "Kopi Janji Jiwa": "#D4A373",   # Warm Caramel Gold
}


def inject_custom_css():
    """Menyuntikkan gaya CSS kustom untuk kartu metrik KPI dan kotak narasi insight."""
    st.markdown(
        f"""
        <style>
        .kpi-card {{
            background-color: {COFFEE_PALETTE["cream_latte"]};
            border-left: 5px solid {COFFEE_PALETTE["roasted_brown"]};
            border-radius: 10px;
            padding: 16px 18px;
            box-shadow: 0 2px 6px rgba(60, 42, 33, 0.08);
            margin-bottom: 10px;
        }}
        .kpi-title {{
            font-size: 0.85rem;
            font-weight: 600;
            color: {COFFEE_PALETTE["mocha_medium"]};
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 4px;
        }}
        .kpi-value {{
            font-size: 1.65rem;
            font-weight: 800;
            color: {COFFEE_PALETTE["espresso_dark"]};
            line-height: 1.2;
        }}
        .kpi-sub {{
            font-size: 0.80rem;
            color: #5C4B43;
            margin-top: 4px;
        }}
        .insight-box {{
            background-color: #FDF8EE;
            border: 1px solid {COFFEE_PALETTE["caramel_gold"]};
            border-left: 4px solid {COFFEE_PALETTE["caramel_gold"]};
            border-radius: 8px;
            padding: 12px 16px;
            font-size: 0.92rem;
            color: {COFFEE_PALETTE["espresso_dark"]};
            margin-top: 8px;
            margin-bottom: 24px;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(title: str, value: str, subtitle: str = ""):
    """Menampilkan kartu KPI kustom bergaya coffeehouse."""
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-title">{title}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_insight_box(text: str):
    """Menampilkan kotak ringkasan interpretasi (data storytelling) di bawah grafik."""
    st.markdown(
        f'<div class="insight-box"><strong>Temuan Utama:</strong> {text}</div>',
        unsafe_allow_html=True,
    )


def apply_coffee_theme(fig, title: str = None, height: int = 430):
    """Menerapkan standar tipografi, palet latar, dan tata letak anti-chartjunk pada grafik Plotly."""
    fig.update_layout(
        title=dict(
            text=title if title else fig.layout.title.text,
            font=dict(size=16, color=COFFEE_PALETTE["espresso_dark"], family="sans-serif"),
            x=0,
            xanchor="left",
        ),
        font=dict(color=COFFEE_PALETTE["espresso_dark"], family="sans-serif", size=12),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor=COFFEE_PALETTE["warm_paper"],
        height=height,
        margin=dict(t=60, l=35, r=25, b=40),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(255,255,255,0.7)",
        ),
    )
    fig.update_xaxes(
        showgrid=False,
        linecolor=COFFEE_PALETTE["grid_line"],
        tickfont=dict(color=COFFEE_PALETTE["espresso_dark"]),
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor=COFFEE_PALETTE["grid_line"],
        zeroline=False,
        tickfont=dict(color=COFFEE_PALETTE["espresso_dark"]),
    )
    return fig