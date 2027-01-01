"""
streamlit_app.py
Aplikasi Web Analisis Google Trends
Mata Kuliah Pemrograman Python (Basic Programming)

Menjalankan di laptop:   streamlit run streamlit_app.py
                          (Mac: python3 -m streamlit run streamlit_app.py)
Versi online:            unggah ke GitHub, lalu deploy di share.streamlit.io
                          (langkah lengkap: PANDUAN_ONLINE.md)

Susunan file ini:
    BAGIAN 1  Pengaturan (nama aplikasi, nama tab)   <- paling sering diubah
    BAGIAN 2  Fungsi bantu
    BAGIAN 3  Panel kiri (sidebar): memilih data
    BAGIAN 4  Membaca data
    BAGIAN 5  Angka utama
    BAGIAN 6  Isi setiap tab
"""
import os
import tempfile

import streamlit as st

from utilitas import baca_trends_teks, daftar_kata_kunci, format_tanggal
from analisis import ringkasan, temuan
from grafik import (
    figure_tren,
    figure_perbandingan,
    figure_bulanan,
    figure_dashboard,
    gambar_pie,
)
from laporan import teks_laporan, simpan_semua
from matplotlib.figure import Figure

# =============================================================================
# BAGIAN 1. PENGATURAN (boleh diubah)
# =============================================================================
NAMA_APLIKASI = "Radar Kopi Kekinian Indonesia"
SUBJUDUL = "Membandingkan minat pencarian Kopi Kenangan, Janji Jiwa, Fore Coffee, Point Coffee, dan Tomoro Coffee di Google Trends."
NAMA_TAB = ["Ringkasan", "Grafik Tren", "Perbandingan", "Per Bulan", "Data", "Unduh Laporan", "Tentang"]
FUN_FACTS_KOPI = [
    "Di Google Trends, lonjakan kopi kekinian sering barengan sama momen gajian, cuaca panas, atau awal musim hujan.",
    "Kopi susu gula aren jadi jembatan banyak Gen Z & milenial yang awalnya kurang suka rasa pahit kopi hitam.",
    "Di dashboard ini, 'tren paling naik' ngelihat arah perubahannya—jadi brand yang skornya nggak paling tinggi pun bisa nyuri start.",
]
FOLDER_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

st.set_page_config(page_title=f"{NAMA_APLIKASI} | 25001050005", layout="wide")
st.markdown(
    """
    <style>
    /* Animasi cangkir kopi di sebelah judul */
    .kopi-cup-anim {
        display: inline-block;
        margin-left: 6px;
        transform-origin: 50% 80%;
        animation: goyangKopi 2.6s ease-in-out infinite;
    }
    @keyframes goyangKopi {
        0%, 100% { transform: rotate(0deg) translateY(0); }
        25%      { transform: rotate(-7deg) translateY(-2px); }
        50%      { transform: rotate(5deg) translateY(-1px); }
        75%      { transform: rotate(-3deg) translateY(0); }
    }

    /* Kartu metrik coklat kopi yang kompak & seragam */
    [data-testid="stMetric"] {
        background: #FBF6F0;
        border: 1px solid #D7B899;
        border-left: 3px solid #6F4E37;
        border-radius: 10px;
        padding: 8px 11px !important;
        min-height: 84px;
        transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 12px rgba(111, 78, 55, 0.12);
        border-color: #6F4E37;
    }
    [data-testid="stMetricLabel"] {
        color: #5D4037 !important;
        font-size: 0.76rem !important;
        font-weight: 600;
        line-height: 1.15 !important;
    }
    [data-testid="stMetricValue"] {
        color: #3E2723 !important;
        font-size: clamp(0.98rem, 1.25vw, 1.2rem) !important;
        line-height: 1.15 !important;
        white-space: normal !important;
        overflow-wrap: anywhere;
    }
    [data-testid="stMetricDelta"] {
        font-size: 0.7rem !important;
        line-height: 1.1 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =============================================================================
# BAGIAN 2. FUNGSI BANTU
# =============================================================================
@st.cache_data
def muat_data(teks):
    """Membaca isi file CSV Google Trends. Hasilnya disimpan (cache) agar tidak dihitung ulang."""
    return baca_trends_teks(teks)


def daftar_file_contoh():
    """Nama-nama file CSV di folder data/."""
    if not os.path.isdir(FOLDER_DATA):
        return []
    return sorted(f for f in os.listdir(FOLDER_DATA) if f.lower().endswith(".csv"))


@st.cache_data
def buat_file_laporan(df, nama_sumber):
    """Membuat laporan TXT, Excel, dan PNG, lalu mengembalikan isinya (bytes) untuk diunduh."""
    with tempfile.TemporaryDirectory() as folder:
        hasil = {}
        for path in simpan_semua(df, folder, nama_sumber):
            with open(path, "rb") as f:
                hasil[os.path.basename(path)] = f.read()
    return hasil


# =============================================================================
# BAGIAN 3. PANEL KIRI (SIDEBAR): MEMILIH DATA
# =============================================================================
with st.sidebar:
    st.header("Data")
    sumber = st.radio("Sumber data", ["File di folder data", "Unggah file CSV"])
    st.caption("Asti Muharani — 25001050005")
  
    teks, nama_file = None, ""
    if sumber == "File di folder data":
        pilihan_file = daftar_file_contoh()
        if pilihan_file:
            nama_file = st.selectbox("Pilih file", pilihan_file)
            with open(os.path.join(FOLDER_DATA, nama_file), encoding="utf-8-sig") as f:
                teks = f.read()
        else:
            st.warning("Folder data/ belum berisi file CSV.")
    else:
        unggahan = st.file_uploader("File CSV dari Google Trends", type=["csv"])
        if unggahan is not None:
            teks = unggahan.getvalue().decode("utf-8-sig", errors="replace")
            nama_file = unggahan.name
    st.divider()
    st.caption("☕ Fun fact kopi")
    if "fun_fact_idx" not in st.session_state:
        st.session_state.fun_fact_idx = 0
    st.markdown(
        f"""
        <div style="background:#FBF6F0; border:1px solid #D7B899; border-left:3px solid #6F4E37;
                    border-radius:10px; padding:10px 12px; color:#3E2723; font-size:0.85rem;">
            {FUN_FACTS_KOPI[st.session_state.fun_fact_idx]}
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Acak fun fact", use_container_width=True):
        st.session_state.fun_fact_idx = (st.session_state.fun_fact_idx + 1) % len(FUN_FACTS_KOPI)
        st.rerun()
    halus = st.checkbox("Haluskan grafik tren (rata-rata 4 periode)")

    with st.expander("Cara mengambil data"):
        st.markdown(
            "1. Buka **trends.google.com**, isi sampai 5 kata kunci.\n"
            "2. Pilih wilayah dan periode.\n"
            "3. Di kotak **Minat seiring waktu**, klik ikon unduh (CSV).\n"
            "4. Unggah file tersebut di sini.\n\n"
            "Nilai Google Trends bersifat relatif (0-100), bukan jumlah pencarian."
        )


# =============================================================================
# BAGIAN 4. MEMBACA DATA
# =============================================================================
st.markdown(
    f'<h1>{NAMA_APLIKASI} <span class="kopi-cup-anim">☕</span></h1>',
    unsafe_allow_html=True,
)
st.write(SUBJUDUL)
st.caption("Nama: Asti Muharani | NIM: 25001050005 | Bisnis Digital | Topik: Tren Kopi Kekinian Indonesia")

if teks is None:
    st.info("Pilih file di panel kiri, atau unggah file CSV dari Google Trends.")
    st.stop()

try:
    df = muat_data(teks)
except ValueError as e:
    st.error(f"File tidak bisa dibaca: {e}")
    st.stop()

kata_kunci = daftar_kata_kunci(df)
ring = ringkasan(df)

st.caption(f"File: {nama_file}  |  {len(df)} periode, {format_tanggal(df['Tanggal'].min())} - "
           f"{format_tanggal(df['Tanggal'].max())}  |  Kata kunci: {', '.join(kata_kunci)}")


# =============================================================================
# BAGIAN 5. ANGKA UTAMA
# =============================================================================
k1, k2, k3, k4 = st.columns(4)
k1.metric("Kata kunci", len(kata_kunci))
k2.metric("Periode", len(df))
k3.metric(f"Paling dicari (rata-rata {ring.iloc[0]['Rata-rata']})", ring.iloc[0]["Kata Kunci"])
naik = ring.sort_values("Kemiringan", ascending=False).iloc[0]
k4.metric("Tren paling naik", naik["Kata Kunci"], f"{naik['Kemiringan']:+.2f} poin/periode")


# =============================================================================
# BAGIAN 6. ISI SETIAP TAB
# =============================================================================
tabs = st.tabs(NAMA_TAB)

with tabs[0]:   # Ringkasan
    tabel = ring.copy()
    tabel["Tanggal Puncak"] = tabel["Tanggal Puncak"].map(format_tanggal)
    st.dataframe(tabel.drop(columns=["Kemiringan"]), hide_index=True, width="stretch")
    st.subheader("Temuan")
    for kalimat in temuan(df):
        st.markdown(f"- {kalimat}")

with tabs[1]:   # Grafik Tren
    st.pyplot(figure_tren(df, halus))

with tabs[2]:  # Perbandingan
    st.markdown("#### Perbandingan Rata-rata & Porsi Minat")
    st.pyplot(figure_perbandingan(df))
    st.markdown("#### Diagram Lingkaran Proporsi Minat")
    kol_kiri, _ = st.columns([1.2, 1])
    with kol_kiri:
        fig_pie = Figure(figsize=(4.8, 3.6), dpi=100)
        gambar_pie(fig_pie.add_subplot(111), df)
        fig_pie.tight_layout()
        st.pyplot(fig_pie, width="content")
           
with tabs[3]:   # Per Bulan
    st.pyplot(figure_bulanan(df))

with tabs[4]:   # Data
    data_tampil = df.copy()
    data_tampil["Tanggal"] = data_tampil["Tanggal"].map(format_tanggal)
    st.dataframe(data_tampil, hide_index=True, width="stretch")
    st.download_button(
        label="Unduh CSV hasil rapi",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="kopi_kekinian_bersih.csv",
        mime="text/csv",
    )
with tabs[5]:   # Unduh Laporan
    st.write("Unduh hasil analisis untuk laporan.")
    file_laporan = buat_file_laporan(df, nama_file)
    jenis = {".txt": "text/plain",
             ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
             ".png": "image/png"}
    kolom = st.columns(len(file_laporan))
    for (nama, isi), kol in zip(file_laporan.items(), kolom):
        ekstensi = os.path.splitext(nama)[1]
        kol.download_button(f"Unduh {ekstensi.upper()[1:]}", data=isi, file_name=nama,
                            mime=jenis.get(ekstensi, "application/octet-stream"), width="stretch")
    st.subheader("Pratinjau laporan")
    st.code(teks_laporan(df, nama_file), language=None)
    st.subheader("Dashboard")
    st.pyplot(figure_dashboard(df))
    st.markdown("**Diagram Lingkaran Proporsi Minat**")
    kol_kiri, _ = st.columns([1.2, 1])
    with kol_kiri:
        fig_pie = Figure(figsize=(4.8, 3.6), dpi=100)
        gambar_pie(fig_pie.add_subplot(111), df)
        fig_pie.tight_layout()
        st.pyplot(fig_pie)

with tabs[6]:   # Tentang
    st.subheader("Tentang Aplikasi")
    st.markdown(
        "**Dibuat oleh:** Asti Muharani (25001050005) — Bisnis Digital, BIM University  \n"
        "**Topik:** Topik 5 — Kopi Kekinian di Indonesia  \n"
        "**Sumber data:** Google Trends (`kopi_trends.csv` di folder `data/`)  \n"
        "**Rentang periode:** 53 periode (28 Des 2025 – 27 Des 2026)  \n"
        "**Kata kunci:** Kopi Kenangan, Janji Jiwa, Fore Coffee, Point Coffee, Tomoro Coffee"
    )

    st.divider()
    st.markdown("#### Panduan Singkat Fitur")
    st.markdown(
        "- **Ringkasan:** Metrik utama, tabel performa, dan poin temuan otomatis.\n"
        "- **Grafik Tren:** Pergerakan minat pencarian dari waktu ke waktu.\n"
        "- **Perbandingan:** Rata-rata, porsi, dan diagram lingkaran antar-merek.\n"
        "- **Per Bulan:** Peta panas (*heatmap*) pola minat bulanan.\n"
        "- **Data:** Tabel mentah/terfilter serta unduh CSV hasil rapi.\n"
        "- **Unduh Laporan:** Ekspor ringkasan TXT, Excel, dan dashboard PNG."
    )

    st.divider()
    st.markdown("#### Catatan Metodologi")
    st.info(
        "Nilai pada Google Trends bersifat relatif (skala 0–100), bukan jumlah pencarian absolut. "
        "Gunakan filter kata kunci di panel kiri untuk membandingkan merek tertentu secara dinamis."
    )
    jumlah_kata_kunci = len([c for c in df.columns if c != "Tanggal"])
    st.caption(
        f"Data aktif saat ini: {len(df)} periode × {jumlah_kata_kunci} kata kunci terpilih."
    )
    st.divider()
    st.markdown("### ☕ Pojok Voting: Brand Kopi Favoritmu")
    st.caption("Pilih satu dari 5 brand kopi kekinian dan lihat rekap suaranya secara langsung.")

    st.markdown(
        """
        <style>
        .kopi-card {
            background: linear-gradient(135deg, #FBF6F0 0%, #F2E5D5 100%);
            border: 1px solid #D7B899;
            border-radius: 16px;
            padding: 18px 20px;
            margin: 8px 0 14px 0;
            box-shadow: 0 4px 14px rgba(74, 44, 24, 0.08);
        }
        .kopi-title {
            color: #3E2723;
            font-weight: 700;
            font-size: 1.05rem;
            margin-bottom: 4px;
        }
        .kopi-sub {
            color: #6D4C41;
            font-size: 0.9rem;
            margin-bottom: 0;
        }
        </style>
        <div class="kopi-card">
            <div class="kopi-title">🤎 Tim Espresso atau Tim Susu Gula Aren?</div>
            <p class="kopi-sub">Isi nama panggilan (opsional), pilih brand favoritmu, lalu klik Kirim Pilihan.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    daftar_kopi = [
        "Kopi Kenangan",
        "Janji Jiwa",
        "Fore Coffee",
        "Point Coffee",
        "Tomoro Coffee",
    ]

    if "votes_kopi" not in st.session_state:
        st.session_state.votes_kopi = {brand: 0 for brand in daftar_kopi}
    if "riwayat_vote_kopi" not in st.session_state:
        st.session_state.riwayat_vote_kopi = []

    with st.form("form_voting_kopi", clear_on_submit=True):
        col_nama, col_brand = st.columns([1, 1.4])
        with col_nama:
            nama_pemilih = st.text_input("Nama / Inisial (opsional)", placeholder="mis. Asti / Rina")
        with col_brand:
            brand_pilihan = st.radio(
                "Brand kopi favorit",
                daftar_kopi,
                horizontal=False,
            )
        catatan_kopi = st.text_input("Menu andalan / alasan singkat (opsional)", placeholder="mis. Aren Latte, dingin")
        kirim_vote = st.form_submit_button("☕ Kirim Pilihan")

    if kirim_vote:
        st.session_state.votes_kopi[brand_pilihan] += 1
        st.session_state.riwayat_vote_kopi.append({
            "Nama": nama_pemilih.strip() if nama_pemilih.strip() else "Anonim",
            "Brand": brand_pilihan,
            "Catatan": catatan_kopi.strip() if catatan_kopi.strip() else "-",
        })
        st.success(f"Makasih! Suara kamu untuk **{brand_pilihan}** sudah tercatat.")

    total_suara = sum(st.session_state.votes_kopi.values())
    st.markdown("#### Rekap Suara Sementara")
    if total_suara == 0:
        st.info("Belum ada suara masuk di sesi ini. Jadilah yang pertama memilih!")
    else:
        for brand in daftar_kopi:
            jumlah = st.session_state.votes_kopi[brand]
            persen = (jumlah / total_suara) * 100
            st.write(f"**{brand}** — {jumlah} suara ({persen:.1f}%)")
            st.progress(min(jumlah / total_suara, 1.0))

        df_votes = pd.DataFrame(st.session_state.riwayat_vote_kopi)
        with st.expander("Lihat log suara sesi ini"):
            st.dataframe(df_votes, use_container_width=True, hide_index=True)

        st.download_button(
            label="Unduh Rekap Voting (CSV)",
            data=df_votes.to_csv(index=False).encode("utf-8"),
            file_name="voting_kopi_kekinian.csv",
            mime="text/csv",
        )
