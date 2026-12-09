# modul10/banding_wilayah.py
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Perbandingan Wilayah", layout="wide")
BERKAS_BAWAAN = Path(__file__).resolve().parent.parent / "data" / "penjualan.csv"

@st.cache_data
def muat_data(path):
    df = pd.read_csv(path)
    df["tanggal"] = pd.to_datetime(df["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df

df = muat_data(str(BERKAS_BAWAAN))

st.title("Dasbor Perbandingan Wilayah")
semua_wilayah = sorted(df["wilayah"].unique())
pilihan = st.sidebar.multiselect("Pilih Wilayah", semua_wilayah, default=semua_wilayah)

hasil = df[df["wilayah"].isin(pilihan)]
if hasil.empty:
    st.warning("Pilih minimal satu wilayah.")
    st.stop()

ringkasan = hasil.groupby("wilayah", as_index=False).agg(
    total_omzet=("total", "sum"),
    jumlah_transaksi=("id_transaksi", "count"),
    unit_terjual=("jumlah", "sum"),
)

col1, col2 = st.columns(2)
with col1:
    st.subheader("Total Omzet per Wilayah")
    st.bar_chart(ringkasan, x="wilayah", y="total_omzet")
with col2:
    st.subheader("Unit Terjual per Wilayah")
    st.bar_chart(ringkasan, x="wilayah", y="unit_terjual")

st.subheader("Tabel Ringkasan Wilayah")
st.dataframe(ringkasan, hide_index=True)