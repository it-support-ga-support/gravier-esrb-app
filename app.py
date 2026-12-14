from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

# Konfigurasi dasar halaman Streamlit
st.set_page_config(
    page_title="GRAVIER - Game Rating & Age Verifier",
    page_icon="🎮",
    layout="centered",
)

# 1. Fungsi untuk memuat model hasil export Google Colab (.joblib)
@st.cache_resource
def muat_model():
    lokasi_model = Path(__file__).resolve().parent / "gravier_best_model.joblib"
    return joblib.load(lokasi_model)

artefak = muat_model()
preprocessor = artefak["preprocessor"]
model = artefak["model"]
urutan_kolom = list(preprocessor.feature_names_in_)

# Mengambil pilihan kategori Genre dan Platform langsung dari OneHotEncoder
ohe = preprocessor.named_transformers_["cat"]
daftar_genre = list(ohe.categories_[0])
daftar_platform = list(ohe.categories_[1])

# Keterangan singkat untuk tiap label rating ESRB
label_esrb = {
    "E": "Everyone (Semua Umur)",
    "E10+": "Everyone 10+ (Anak Usia 10 Tahun ke Atas)",
    "T": "Teen (Remaja 13 Tahun ke Atas)",
    "M": "Mature 17+ (Dewasa 17 Tahun ke Atas)",
}

# 2. Judul dan deskripsi aplikasi
st.title("🎮 GRAVIER — Game Rating & Age Verifier")
st.caption("Klasifikasi Kelayakan Usia Video Game Berdasarkan Standar Rating ESRB (Random Forest)")
st.divider()

# 3. Form input metadata katalog game (9 fitur sesuai model Part 2)
st.subheader("Input Metadata Game")

kol1, kol2 = st.columns(2)

with kol1:
    platform = st.selectbox("Platform Konsol / PC", options=daftar_platform, index=daftar_platform.index("PC"))
    genre = st.selectbox("Genre Game", options=daftar_genre, index=daftar_genre.index("Action"))
    year_of_release = st.number_input("Tahun Rilis (Year of Release)", min_value=1980, max_value=2030, value=2015, step=1)
    developer_freq = st.number_input(
        "Frekuensi Developer (Default = 0.0016)",
        min_value=0.0, max_value=1.0, value=0.0016, step=0.001, format="%.4f"
    )

with kol2:
    critic_score = st.number_input("Critic Score (0 - 100)", min_value=0.0, max_value=100.0, value=72.0, step=1.0)
    critic_count = st.number_input("Critic Count (Jumlah Kritikus)", min_value=0, max_value=500, value=25, step=1)
    user_score = st.number_input("User Score (0 - 10)", min_value=0.0, max_value=10.0, value=7.5, step=0.1)
    user_count = st.number_input("User Count (Jumlah Ulasan Pemain)", min_value=0, max_value=50000, value=60, step=5)

publisher_freq = st.number_input(
    "Frekuensi Publisher (Default = 0.0315)",
    min_value=0.0, max_value=1.0, value=0.0315, step=0.005, format="%.4f"
)

# 4. Tombol prediksi kelayakan usia
if st.button("Prediksi Kelayakan Usia", type="primary", width="stretch"):
    # Susun input pengguna menjadi DataFrame sesuai urutan fitur pada preprocessor
    data_input = pd.DataFrame([{
        "Platform": platform,
        "Year_of_Release": float(year_of_release),
        "Genre": genre,
        "Critic_Score": float(critic_score),
        "Critic_Count": float(critic_count),
        "User_Score": float(user_score),
        "User_Count": float(user_count),
        "Developer_Freq": float(developer_freq),
        "Publisher_Freq": float(publisher_freq),
    }])[urutan_kolom]

    # Transformasi data dengan preprocessor lalu prediksi memakai Random Forest
    X_siap = preprocessor.transform(data_input)
    prediksi_kelas = str(model.predict(X_siap)[0])
    nilai_proba = model.predict_proba(X_siap)[0]

    # Petakan probabilitas sesuai urutan kelas internal model (model.classes_)
    peta_proba = dict(zip(model.classes_, nilai_proba))

    st.divider()
    st.subheader("Hasil Prediksi Model")
    st.metric(
        label="Prediksi Rating ESRB",
        value=f"{prediksi_kelas} — {label_esrb[prediksi_kelas]}",
        delta=f"Keyakinan Model: {peta_proba[prediksi_kelas] * 100:.2f}%",
    )

    # Keputusan bisnis: Hijau untuk E / E10+, Merah untuk T / M
    if prediksi_kelas in ["E", "E10+"]:
        st.success(f"✅ AMAN UNTUK ANAK-ANAK (Kategori {prediksi_kelas}: layak untuk kelompok usia anak)")
    else:
        st.error(f"⛔ DILARANG UNTUK ANAK / ZONA TERBATAS (Kategori {prediksi_kelas}: khusus remaja 13+ / dewasa 17+)")

    # Tabel dan grafik batang probabilitas keempat kelas ESRB
    st.write("**Probabilitas Prediksi Tiap Kelas Rating (`predict_proba`):**")
    kelas_urut = ["E", "E10+", "T", "M"]
    df_proba = pd.DataFrame({
        "Kelas Rating": kelas_urut,
        "Keterangan": [label_esrb[k] for k in kelas_urut],
        "Probabilitas (%)": [round(float(peta_proba[k]) * 100, 2) for k in kelas_urut],
    })

    st.bar_chart(df_proba.set_index("Kelas Rating")["Probabilitas (%)"])
    st.dataframe(df_proba, width="stretch", hide_index=True)
