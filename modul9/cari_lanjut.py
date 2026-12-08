import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pencarian Lanjutan", layout="wide")

@st.cache_data
def muat_data(path):
    df = pd.read_csv(path, parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df

df = muat_data("data/penjualan.csv")
st.title("Pencarian Data Penjualan Lanjutan")

kata_input = st.text_input(
    "Kata kunci (pisahkan dengan koma bila lebih dari satu)",
    placeholder="mis. buku, mouse, jakarta",
)
pilihan_kolom = ["Semua kolom teks", "produk", "kategori", "wilayah"]
kolom_pilih = st.selectbox("Cari pada kolom", pilihan_kolom)

harga_min = int(df["harga_satuan"].min())
harga_max = int(df["harga_satuan"].max())
rentang_harga = st.slider(
    "Rentang harga satuan (Rp)",
    min_value=harga_min,
    max_value=harga_max,
    value=(harga_min, harga_max),
    step=5000,
)

hasil = df[df["harga_satuan"].between(rentang_harga[0], rentang_harga[1])].copy()

daftar_kata = [k.strip().lower() for k in kata_input.split(",") if k.strip()]
kolom_teks = ["produk", "kategori", "wilayah"]
target_kolom = kolom_teks if kolom_pilih == "Semua kolom teks" else [kolom_pilih]

if daftar_kata:
    masker_kata = pd.Series(False, index=hasil.index)
    for kata in daftar_kata:
        cocok_kolom = hasil[target_kolom].apply(
            lambda s: s.str.contains(kata, case=False, na=False, regex=False)
        )
        masker_kata = masker_kata | cocok_kolom.any(axis=1)
    hasil = hasil[masker_kata]

st.write(f"Jumlah hasil ditemukan: {len(hasil)} baris.")

if hasil.empty:
    st.warning("Tidak ada data yang sesuai dengan kata kunci dan rentang harga.")
    st.stop()

st.dataframe(hasil, hide_index=True)
st.download_button(
    "Unduh hasil pencarian (CSV)",
    data=hasil.to_csv(index=False).encode("utf-8"),
    file_name="hasil_cari_lanjut.csv",
    mime="text/csv",
)
