# 📊 Analisis Kualitas Tidur dan Tingkat Stres

Program Python untuk menganalisis data survei mengenai hubungan antara kualitas tidur dan tingkat stres menggunakan analisis statistik dan visualisasi data.

## 📋 Deskripsi

Program ini dirancang untuk mengolah dan menganalisis data survei yang mengukur:
- **Kualitas Tidur** (6 indikator dengan skala Likert 1-5)
- **Tingkat Stres** (6 indikator dengan skala Likert 1-5)
- **Hubungan** antara kedua variabel tersebut

Program menghasilkan analisis statistik lengkap, visualisasi data, dan laporan yang siap digunakan untuk keperluan jurnal atau penelitian.

## ✨ Fitur Utama

### 1. Analisis Statistik
- ✅ Statistik deskriptif (mean, median, standar deviasi, min, max)
- ✅ Analisis demografis (berdasarkan jenis kelamin, usia, pekerjaan)
- ✅ Analisis korelasi Pearson dengan uji signifikansi
- ✅ Analisis durasi tidur
- ✅ Analisis faktor yang mempengaruhi kualitas tidur

### 2. Visualisasi Data
- 📈 Histogram distribusi skor
- 📊 Scatter plot korelasi
- 📉 Bar chart perbandingan demografis
- 📦 Box plot perbandingan variabel

### 3. Output
- 📄 Laporan lengkap di console
- 🖼️ File gambar visualisasi (PNG, 300 DPI)
- 📊 File Excel hasil analisis

## 🛠️ Instalasi

### Prasyarat
- Python 3.8 atau lebih baru
- Linux/Ubuntu (untuk pengguna lain, sesuaikan perintah)

### Langkah Instalasi

#### Opsi 1: Menggunakan Virtual Environment (Direkomendasikan)

```bash
# 1. Clone atau download repository
cd ~/jurnal

# 2. Install python3-venv jika belum ada
sudo apt update
sudo apt install python3-venv python3-full

# 3. Buat virtual environment
python3 -m venv venv

# 4. Aktifkan virtual environment
source venv/bin/activate

# 5. Install dependencies
pip install --upgrade pip
pip install pandas numpy matplotlib seaborn scipy openpyxl
```

#### Opsi 2: Menggunakan Script Otomatis

```bash
# 1. Buat file setup script
chmod +x setup_and_run.sh

# 2. Jalankan setup
./setup_and_run.sh
```

## 📦 Dependencies

```
pandas >= 1.5.0
numpy >= 1.23.0
matplotlib >= 3.6.0
seaborn >= 0.12.0
scipy >= 1.9.0
openpyxl >= 3.0.0
```

## 🚀 Cara Penggunaan

### 1. Persiapan Data

Pastikan file Excel Anda memiliki struktur kolom berikut:
- Timestamp
- Nama
- Usia
- Jenis Kelamin
- Pekerjaan / Status
- 6 kolom pertanyaan kualitas tidur (skala 1-5)
- 6 kolom pertanyaan tingkat stres (skala 1-5)
- Kolom tambahan lainnya

Simpan file dengan nama `data_survei.xlsx` di folder yang sama dengan script.

### 2. Menjalankan Program

```bash
# Aktifkan virtual environment (jika belum)
source venv/bin/activate

# Jalankan program
python analisis_tidur_stres.py
```

### 3. Menonaktifkan Virtual Environment

```bash
deactivate
```

## 📁 Struktur File

```
jurnal/
│
├── venv/                          # Virtual environment (dibuat otomatis)
├── analisis_tidur_stres.py        # Script utama
├── data_survei.xlsx               # Data input (Anda sediakan)
├── setup_and_run.sh               # Script setup otomatis
├── README.md                      # Dokumentasi ini
│
└── Output (dibuat setelah run):
    ├── analisis_tidur_stres.png   # Visualisasi grafik
    └── hasil_analisis.xlsx        # Hasil analisis
```

## 📊 Output yang Dihasilkan

### 1. Console Output
```
========================================
LAPORAN ANALISIS DATA
========================================
Total Responden: 23

STATISTIK DESKRIPTIF
- Kualitas Tidur: Mean, Median, Std Dev
- Tingkat Stres: Mean, Median, Std Dev

ANALISIS DEMOGRAFIS
- Berdasarkan Jenis Kelamin
- Berdasarkan Usia
- Berdasarkan Pekerjaan

ANALISIS KORELASI
- Koefisien Korelasi Pearson (r)
- P-value dan Signifikansi
- Interpretasi Kekuatan Hubungan
```

### 2. File Visualisasi (`analisis_tidur_stres.png`)
Berisi 6 grafik:
1. Distribusi Skor Kualitas Tidur
2. Distribusi Skor Tingkat Stres
3. Scatter Plot Korelasi
4. Rata-rata Skor per Jenis Kelamin
5. Rata-rata Skor per Kelompok Usia
6. Box Plot Perbandingan

### 3. File Excel (`hasil_analisis.xlsx`)
Berisi 2 sheet:
- **Data Lengkap**: Data mentah dengan skor yang sudah dihitung
- **Statistik**: Ringkasan statistik deskriptif

## 🔧 Kustomisasi

### Mengubah Nama File Input

Edit baris berikut di `analisis_tidur_stres.py`:

```python
file_path = "data_survei.xlsx"  # Ganti dengan nama file Anda
```

### Menambah Analisis Tambahan

Anda dapat menambahkan metode baru ke class `SleepStressAnalyzer`:

```python
def analisis_custom(self):
    # Kode analisis Anda
    pass
```

## 📖 Contoh Interpretasi Hasil

### Korelasi Pearson

| Nilai r | Interpretasi |
|---------|--------------|
| 0.00 - 0.29 | Korelasi lemah |
| 0.30 - 0.69 | Korelasi sedang |
| 0.70 - 1.00 | Korelasi kuat |

### P-value

- **p < 0.05**: Hubungan signifikan secara statistik
- **p ≥ 0.05**: Hubungan tidak signifikan

## 🐛 Troubleshooting

### Error: File not found

```bash
# Pastikan file Excel ada di folder yang benar
ls -la data_survei.xlsx

# Jika tidak ada, pindahkan file ke folder jurnal
mv /path/to/file/data_survei.xlsx ~/jurnal/
```

### Error: No module named 'pandas'

```bash
# Pastikan virtual environment aktif
source venv/bin/activate

# Install ulang dependencies
pip install pandas numpy matplotlib seaborn scipy openpyxl
```

### Error: Permission denied

```bash
# Berikan permission execute pada script
chmod +x setup_and_run.sh
chmod +x analisis_tidur_stres.py
```

### Visualisasi tidak muncul

```bash
# Install backend untuk matplotlib
sudo apt install python3-tk

# Atau gunakan backend non-GUI
# Edit script, tambahkan di awal:
# matplotlib.use('Agg')
```

## 📚 Referensi

- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/index.html)
- [Seaborn Documentation](https://seaborn.pydata.org/)
- [SciPy Documentation](https://docs.scipy.org/doc/scipy/)

## 👨‍💻 Pengembangan

### Menambahkan Fitur Baru

1. Fork repository ini
2. Buat branch baru (`git checkout -b fitur-baru`)
3. Commit perubahan (`git commit -am 'Menambahkan fitur baru'`)
4. Push ke branch (`git push origin fitur-baru`)
5. Buat Pull Request

## 📝 Lisensi

Program ini dibuat untuk keperluan penelitian dan pendidikan.

## 🙏 Acknowledgments

- Tim peneliti kualitas tidur dan stres
- Responden survei
- Komunitas Python dan data science

---

**Update Terakhir**: Desember 2025

**Versi**: 1.0.0

---

## 📌 Quick Start Guide

```bash
# 1. Setup (hanya sekali)
cd ~/jurnal
python3 -m venv venv
source venv/bin/activate
pip install pandas numpy matplotlib seaborn scipy openpyxl

# 2. Setiap kali menjalankan
source venv/bin/activate
python analisis_tidur_stres.py
deactivate

# 3. Lihat hasil
ls -lh analisis_tidur_stres.png hasil_analisis.xlsx
```

**Selamat menganalisis data! 🎉**