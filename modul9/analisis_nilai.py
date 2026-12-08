import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Analisis Nilai Mahasiswa", layout="wide")

@st.cache_data
def muat_nilai(path):
    df = pd.read_csv(path)
    df["nilai_akhir"] = 0.4 * df["nilai_uts"] + 0.6 * df["nilai_uas"]
    return df

df = muat_nilai("data/nilai.csv")
st.title("Analisis Nilai Mahasiswa")

semua_prodi = sorted(df["prodi"].unique())
prodi_pilihan = st.multiselect("Filter Program Studi", semua_prodi, default=semua_prodi)

hasil = df[df["prodi"].isin(prodi_pilihan)]
if hasil.empty:
    st.warning("Tidak ada data mahasiswa untuk pilihan program studi ini.")
    st.stop()

rata_rata = hasil["nilai_akhir"].mean()
tertinggi = hasil["nilai_akhir"].max()
persen_60_ke_atas = (hasil["nilai_akhir"] >= 60).mean() * 100

k1, k2, k3 = st.columns(3)
k1.metric("Rata-rata Nilai Akhir", f"{rata_rata:.2f}")
k2.metric("Nilai Akhir Tertinggi", f"{tertinggi:.2f}")
k3.metric("Nilai Akhir >= 60", f"{persen_60_ke_atas:.1f}%")

kol_kiri, kol_kanan = st.columns(2)
with kol_kiri:
    st.subheader("Rata-rata Nilai Akhir per Program Studi")
    rata_prodi = (
        hasil.groupby("prodi", as_index=False)["nilai_akhir"]
        .mean()
        .sort_values("nilai_akhir", ascending=False)
    )
    st.bar_chart(rata_prodi, x="prodi", y="nilai_akhir")

with kol_kanan:
    st.subheader("Histogram Nilai Akhir")
    cacah, tepi = np.histogram(hasil["nilai_akhir"], bins=6)
    label_bin = [f"{i + 1:02d}: {tepi[i]:.1f}-{tepi[i + 1]:.1f}" for i in range(len(cacah))]
    df_hist = pd.DataFrame({"rentang_nilai": label_bin, "jumlah_mhs": cacah})
    st.bar_chart(df_hist, x="rentang_nilai", y="jumlah_mhs")

st.subheader("Data Nilai Mahasiswa")
st.dataframe(hasil, hide_index=True)
