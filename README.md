# Radar Kopi Kekinian Indonesia ☕

Aplikasi web interaktif untuk menganalisis data **Google Trends** pada topik **Kopi Kekinian di Indonesia**, seperti membandingkan minat pencarian *Kopi Kenangan*, *Janji Jiwa*, *Fore Coffee*, *Point Coffee*, dan *Tomoro Coffee* dari waktu ke waktu. Hasil analisisnya dirangkum menjadi angka utama, tabel ringkasan per kata kunci, kalimat temuan otomatis, grafik tren (dengan opsi penghalusan), perbandingan porsi minat, peta panas (*heatmap*) bulanan, kotak *fun fact* interaktif di sidebar, serta paket laporan yang bisa diunduh dalam format TXT, Excel, dan PNG.

Aplikasi ini dibangun menggunakan **Python** dan **Streamlit**, lalu di-*deploy* secara daring melalui **GitHub** dan **Streamlit Community Cloud**, sehingga dapat diakses siapa saja lewat tautan tanpa perlu instalasi rumit di perangkat pengguna.

Proyek ini disusun sebagai bahan UAS mata kuliah **Pemrograman Python (Basic Programming)**, Program Studi Bisnis Digital — BIM University.

---

## Identitas Pembuat

| Bagian | Isian |
| --- | --- |
| Nama | Asti Muharani |
| NIM | 25001050005 |
| Nomor dan nama topik | Topik 5 - Kopi kekinian |
| Link aplikasi online | https://uas-kopi-trends-25001050005-q5jgrrr3zk4rcbj8dhd3mp.streamlit.app |
| Link repositori GitHub | https://github.com/astimuh111-boop/uas-kopi-trends-25001050005 |

## Sumber Data
Data Google Trends asli sesuai Topik 5 (disimpan di folder data/).

| Bagian | Isian |
| --- | --- |
| Kata kunci | Kopi Kenangan, Janji Jiwa, Fore Coffee, Point Coffee, Tomoro Coffee |
| Wilayah | Indonesia |
| Periode | 28 Des 2025 – 27 Des 2026 (53 periode) |
| Tanggal unduh | 31 Desember 2026 |

## Daftar Perubahan

| No | Latihan / Bagian | File yang diubah | Ringkasan perubahan |
| --- | --- | --- | --- |
| - | Memasang data sendiri (Bagian C) | `data/` | Memasang data Google Trends Topik 5 (Kopi kekinian) |
| 1 | Nama aplikasi, kalimat pembuka, nama tab | `streamlit_app.py` | Penyesuaian judul, subjudul, dan tab sesuai topik |
| 2 | Warna setiap kata kunci | `grafik.py` | Penyesuaian warna 5 merek kopi pada grafik |
| 3 | Judul grafik dan dashboard | `grafik.py` | Penyesuaian judul grafik dan dashboard PNG |
| 4 | Tema warna halaman & peta panas | `.streamlit/config.toml`, `grafik.py` | Tema aplikasi dan warna peta panas bulanan |
| 5 | Dashboard empat grafik | `grafik.py` | Tata letak 2x2 dashboard (Tren, Rata-rata, Porsi, Bulanan) |
| 6 | Diagram lingkaran | `grafik.py` | Penambahan `gambar_pie` di tab Perbandingan |
| 7 | Gaya garis dan letak legenda | `grafik.py` | Penyesuaian gaya garis dan posisi legenda tren |
| 8 | Identitas pembuat di halaman & laporan | `streamlit_app.py`, `laporan.py` | Menampilkan nama, NIM, dan topik pada halaman & TXT |
| 9 | Kalimat temuan baru | `analisis.py` | Penambahan kalimat temuan di `temuan(df)` & perbaikan indentasi |[cite: 7, 8, 9, 10]
| 10 | Animasi judul | `streamlit_app.py` | Penggantian animasi uap menjadi animasi cangkir kopi (`.kopi-cup-anim`) di sebelah judul |
| 11 | Kartu & sidebar UI | `streamlit_app.py` | Styling kartu metrik coklat kopi dan penempatan blok *Fun Fact Kopi* interaktif di sidebar |
| 12 | Navigasi & dokumentasi | `streamlit_app.py`, `README.md` | Penambahan tab **Tentang** serta perapian indentasi blok sidebar |

---

## Daftar Isi
1. [Fitur](#1-fitur)
2. [Struktur Folder](#2-struktur-folder)
3. [Urutan Panduan](#3-urutan-panduan)
4. [Menjalankan di Laptop](#4-menjalankan-di-laptop)
5. [Mengambil Data dari Google Trends](#5-mengambil-data-dari-google-trends)
6. [Cara Memakai Aplikasi](#6-cara-memakai-aplikasi)
7. [Penjelasan Kode per Modul](#7-penjelasan-kode-per-modul)
8. [Materi Kuliah yang Dipakai](#8-materi-kuliah-yang-dipakai)
9. [Masalah yang Sering Terjadi](#9-masalah-yang-sering-terjadi)
10. [Catatan Data](#10-catatan-data)

---

## 1. Fitur

| Fitur | Keterangan |
|---|---|
| Memilih data | File di folder `data/`, atau unggah file CSV Google Trends langsung di halaman |
| Membaca berbagai format | File Google Trends bahasa Inggris maupun Indonesia, harian/mingguan/bulanan, nilai `<1` otomatis dibaca |
| Angka utama | Banyak kata kunci, banyak periode, kata kunci paling dicari, tren paling naik |
| Tab **Ringkasan** | Tabel per kata kunci (rata-rata, puncak, tanggal puncak, perubahan, arah tren) dan temuan otomatis |
| Tab **Grafik Tren** | Grafik garis minat dari waktu ke waktu, bisa dihaluskan |
| Tab **Perbandingan** | Rata-rata minat dan porsi minat (%) |
| Tab **Per Bulan** | Peta warna (heatmap) rata-rata minat per bulan |
| Tab **Data** | Tabel data yang sudah dirapikan |
| Tab **Unduh Laporan** | Unduh TXT, Excel (4 sheet), dan dashboard PNG |
| Tab **Tentang** | Informasi konteks proyek, metodologi, dan identitas pengembang |
| Fun Fact Kopi (Sidebar) | Kartu fakta singkat bertema kopi dengan tombol **Acak fun fact** (`st.session_state`) |
| Animasi Cangkir Kopi | Efek gerak halus (`.kopi-cup-anim`) di samping judul aplikasi |

---

## 2. Struktur Folder

```text
uas-kopi-trends-25001050005/
├── .streamlit/
│   └── config.toml                                             # konfigurasi tema Streamlit
├── data/
│   └── time_series_ID_20251230-1600_20261230-1917.csv          # data CSV Google Trends Topik 5 (Kopi kekinian)
├── analisis.py                                                 # perhitungan metrik, tren, dan kalimat temuan
├── grafik.py                                                   # visualisasi grafik & dashboard Matplotlib
├── laporan.py                                                  # penyusunan laporan TXT, Excel, dan PNG
├── streamlit_app.py                                            # aplikasi utama Streamlit
├── requirements.txt                                            # daftar dependensi Python
├── .gitignore                                                  # daftar file yang diabaikan Git
├── README.md                                                   # identitas, sumber data, struktur, dan daftar perubahan
├── PANDUAN_INSTALASI.md                                        # panduan instalasi lokal
├── PANDUAN_ONLINE.md                                           # panduan deploy GitHub & Streamlit Cloud
└── PANDUAN_MODIFIKASI.md                                       # daftar latihan modifikasi (Level 1–3)
```

---

## 3. Urutan Panduan

| Urutan | Panduan | Isi | Wajib? |
|---|---|---|---|
| 1 | `PANDUAN_ONLINE.md` | Akun GitHub, unggah proyek, deploy ke Streamlit, dapat link online | Wajib |
| 2 | `PANDUAN_MODIFIKASI.md` | Memasang data sendiri dan 12 latihan mengubah aplikasi | Wajib |
| – | `PANDUAN_INSTALASI.md` | Instal Python dan VS Code untuk mencoba di laptop sebelum diunggah | Disarankan |

Semua pekerjaan bisa dilakukan lewat browser saja (edit kode langsung di GitHub). Menginstal Python di laptop membuat error lebih cepat terlihat, jadi sangat disarankan.

**Cara membuka file panduan (`.md`):**
- Di **GitHub**: klik nama file, isinya tampil rapi.
- Di **VS Code**: buka file, lalu tekan `Ctrl + Shift + V` (Mac: `Command + Shift + V`).
- Di **Notepad / TextEdit**: tetap bisa dibaca, dengan simbol `#`, `|`, `**`.

---

## 4. Menjalankan di Laptop

Sudah menginstal Python dan library (lihat `PANDUAN_INSTALASI.md`)? Buka Terminal di folder proyek, lalu:

| | Windows | Mac |
|---|---|---|
| Instal library (sekali saja) | `pip install -r requirements.txt` | `python3 -m pip install -r requirements.txt` |
| Menjalankan aplikasi | `streamlit run streamlit_app.py` | `python3 -m streamlit run streamlit_app.py` |

Browser terbuka di `http://localhost:8501`. Untuk menghentikan, tekan `Ctrl + C` (Mac: `Control + C`) di Terminal.

---

## 5. Mengambil Data dari Google Trends

1. Buka https://trends.google.com dan pilih **Explore / Jelajahi**.
2. Ketik kata kunci pertama, lalu klik **+ Bandingkan** untuk menambah kata kunci lain (3–5 kata kunci).
3. Atur filter:
   - **Wilayah**: Indonesia (atau sesuai ketentuan topik)
   - **Periode**: minimal "12 bulan terakhir"
4. Pada kotak **Minat seiring waktu**, klik ikon **unduh** (panah ke bawah). File `multiTimeline.csv` akan terunduh.
5. Ganti nama file, misalnya `marketplace_2026.csv`, lalu masukkan ke folder `data/` (lihat `PANDUAN_MODIFIKASI.md` bagian C).

Nomor topik Anda = **angka terakhir NIM**. Daftar topik dan kata kuncinya ada di Rubrik Penilaian UAS.

---

## 6. Cara Memakai Aplikasi

1. Di **panel kiri**, pilih **File di folder data** lalu pilih file, atau pilih **Unggah file CSV** untuk mengunggah file lain.
2. Lihat angka utama dan tab **Ringkasan**.
3. Buka tab **Grafik Tren**, **Perbandingan**, dan **Per Bulan**. Centang **Haluskan grafik tren** agar garis tidak terlalu naik-turun.
4. Di tab **Unduh Laporan**, klik **Unduh TXT**, **Unduh XLSX**, dan **Unduh PNG**.

Jika panel kiri tidak terlihat (misalnya di HP), klik tanda **>** di kiri atas.

---

## 7. Penjelasan Kode per Modul

```
file CSV  ->  utilitas.baca_trends_teks()  ->  DataFrame bersih
                                                    |
                    +-------------------------------+---------------------------+
                    v                               v                           v
             analisis.ringkasan()            grafik.figure_*()          laporan.simpan_semua()
             analisis.temuan()               (Matplotlib)               (TXT, Excel, PNG)
                    |                               |                           |
                    +-------------> streamlit_app.py (halaman web) <------------+
```

| Modul | Fungsi penting | Tugasnya |
|---|---|---|
| `utilitas.py` | `baca_trends_teks(teks)` | Mencari baris judul kolom, membuang keterangan di atasnya, mengubah `<1` menjadi 0.5, merapikan nama kolom `Shopee: (Indonesia)` menjadi `Shopee` |
| `analisis.py` | `ringkasan(df)` | Tabel statistik per kata kunci |
| | `kemiringan_tren(nilai)` | Arah tren dengan regresi linear `np.polyfit` |
| | `porsi_minat`, `rata_bergerak`, `rata_per_bulan` | Persentase, rata-rata bergerak, rata-rata per bulan |
| | `temuan(df)` | Kalimat kesimpulan otomatis |
| `grafik.py` | `figure_tren`, `figure_perbandingan`, `figure_bulanan`, `figure_dashboard` | Membuat grafik Matplotlib |
| `laporan.py` | `teks_laporan`, `simpan_semua` | Menyusun dan menyimpan laporan |
| `streamlit_app.py` | Bagian 1–6 | Halaman web: panel kiri, angka utama, tab, tombol unduh |

---

## 8. Materi Kuliah yang Dipakai

| Materi | Contoh di proyek |
|---|---|
| Variabel, `if`, `for` | `label_tren()`, perulangan setiap kata kunci di `ringkasan()` |
| List dan dictionary | `WARNA`, `NAMA_TAB`, baris hasil `ringkasan()` |
| Fungsi dan modul | 5 file `.py`, masing-masing punya satu tanggung jawab |
| Error handling | `try/except` saat membaca file |
| File processing | Membaca CSV, menulis TXT, Excel, PNG |
| NumPy | `np.polyfit` untuk arah tren |
| Pandas | `read_csv`, `rolling`, `groupby`, `sort_values`, `ExcelWriter` |
| Matplotlib | Grafik garis, batang, heatmap, dashboard |
| Aplikasi web (pengayaan) | Streamlit: `st.sidebar`, `st.tabs`, `st.metric`, `st.dataframe`, `st.download_button` |
| Git dan deploy (pengayaan) | GitHub, Streamlit Community Cloud |

---

## 9. Masalah yang Sering Terjadi

| Masalah | Lihat |
|---|---|
| Python, pip, atau VS Code tidak bisa dipakai | `PANDUAN_INSTALASI.md`, tabel masalah Windows atau Mac |
| Akun GitHub, unggah file, atau deploy gagal | `PANDUAN_ONLINE.md` bagian 6 |
| Aplikasi error setelah kode diubah | `PANDUAN_MODIFIKASI.md` bagian H |
| "Format file tidak dikenali" | File bukan unduhan Google Trends atau sudah diubah di Excel. Unduh ulang dari Google Trends |

---

## 10. Catatan Data

- **Nilai Google Trends bersifat relatif (0–100).** 100 adalah titik minat tertinggi pada periode dan wilayah yang dipilih, bukan jumlah pencarian sebenarnya. Nilai `<1` dibaca sebagai 0.5.
- **Nilai bergantung pada kata kunci yang dipilih.** Mengganti salah satu kata kunci mengubah skala semua nilai.
- **File di folder `data/` adalah data contoh fiktif**, hanya untuk mencoba aplikasi. Untuk tugas, unduh data asli dari https://trends.google.com dan isi bagian Sumber Data di atas.

---

*Pemrograman Python (Basic Programming) - Program Studi Bisnis Digital*
