# GRAVIER — Game Rating & Age Verifier

Aplikasi web sederhana menggunakan **Streamlit** untuk mengklasifikasikan kelayakan usia video game berdasarkan standar rating **ESRB** (`E`, `E10+`, `T`, `M`). Proyek ini dibuat untuk memenuhi **Tugas Besar Machine Learning – Part 3** dengan menghubungkan model **Random Forest Classifier** hasil pelatihan Google Colab (Part 2) ke dalam antarmuka pengguna (*User Interface*).

## Identitas Mahasiswa
* **Nama:** Chandra Dewatama
* **NPM:** 202343501442
* **Kelas:** R7R
* **Mata Kuliah:** Machine Learning

## Struktur Folder
File model hasil export dari Google Colab (`gravier_best_model.joblib`) sudah dimasukkan langsung ke dalam folder *source code* ini:

```text
GRAVIER_ESRB_Streamlit/
├── app.py                       # Source code utama aplikasi UI Streamlit
├── gravier_best_model.joblib    # File model Random Forest & preprocessor dari Google Colab
├── requirements.txt             # Daftar library Python yang dibutuhkan
├── JALANKAN_GRAVIER.bat         # Shortcut menjalankan aplikasi di Windows
└── README.md                    # Penjelasan proyek dan cara menjalankan aplikasi
```

## Cara Instalasi dan Menjalankan Aplikasi

1. **Clone repository ini:**
   ```bash
   git clone https://github.com/it-support-ga-support/gravier-esrb-app.git
   cd gravier-esrb-app
   ```

2. **Install library yang dibutuhkan** *(disarankan memakai Python 3.10 - 3.12)*:
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan aplikasi Streamlit:**
   ```bash
   streamlit run app.py
   ```
   Aplikasi akan otomatis terbuka di browser melalui alamat `http://localhost:8501`.
