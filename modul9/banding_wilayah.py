import pandas as pd
import streamlit as st

st.set_page_config(page_title="Perbandingan Wilayah", layout="wide")

def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")

@st.cache_data
def muat_data(path):
    df = pd.read_csv(path, parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df

df = muat_data("data/penjualan.csv")
st.title("Perbandingan Omzet Antar Wilayah")

daftar_wilayah = sorted(df["wilayah"].unique())
k_pilih1, k_pilih2 = st.columns(2)
wilayah_1 = k_pilih1.selectbox("Pilih Wilayah 1", daftar_wilayah, index=0)
wilayah_2 = k_pilih2.selectbox(
    "Pilih Wilayah 2",
    daftar_wilayah,
    index=1 if len(daftar_wilayah) > 1 else 0,
)

omzet_1 = df[df["wilayah"] == wilayah_1]["total"].sum()
omzet_2 = df[df["wilayah"] == wilayah_2]["total"].sum()
selisih = omzet_1 - omzet_2

m1, m2, m3 = st.columns(3)
m1.metric(f"Omzet {wilayah_1}", rupiah(omzet_1))
m2.metric(f"Omzet {wilayah_2}", rupiah(omzet_2))
m3.metric(
    f"Selisih ({wilayah_1} vs {wilayah_2})",
    rupiah(abs(selisih)),
    delta=f"{selisih:+,.0f}".replace(",", "."),
)

st.subheader("Tren Omzet Bulanan")
df_dua = df[df["wilayah"].isin([wilayah_1, wilayah_2])].copy()
df_dua["bulan"] = df_dua["tanggal"].dt.to_period("M").dt.to_timestamp()

tren_wilayah = (
    df_dua.groupby(["bulan", "wilayah"])["total"]
    .sum()
    .unstack(fill_value=0)
)
st.line_chart(tren_wilayah)
