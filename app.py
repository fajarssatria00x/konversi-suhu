import streamlit as st
import pandas as pd

# ---------------------------------------------------------------
# Aplikasi Konversi Satuan Suhu (Celcius, Fahrenheit, Kelvin, Reamur)
# Tugas PTI 12 - No. 2
# ---------------------------------------------------------------

st.set_page_config(page_title="Konversi Suhu", page_icon="🌡️", layout="centered")

UNITS = ["Celcius", "Fahrenheit", "Kelvin", "Reamur"]
SYMBOL = {"Celcius": "°C", "Fahrenheit": "°F", "Kelvin": "K", "Reamur": "°R"}
ABSOLUTE_ZERO_C = -273.15


def to_celsius(value: float, unit: str) -> float:
    """Ubah suhu dari satuan apa pun ke Celcius (satuan perantara)."""
    if unit == "Celcius":
        return value
    if unit == "Fahrenheit":
        return (value - 32) * 5 / 9
    if unit == "Kelvin":
        return value - 273.15
    if unit == "Reamur":
        return value * 5 / 4
    raise ValueError("Satuan tidak dikenal")


def from_celsius(celsius: float, unit: str) -> float:
    """Ubah suhu dari Celcius ke satuan tujuan."""
    if unit == "Celcius":
        return celsius
    if unit == "Fahrenheit":
        return celsius * 9 / 5 + 32
    if unit == "Kelvin":
        return celsius + 273.15
    if unit == "Reamur":
        return celsius * 4 / 5
    raise ValueError("Satuan tidak dikenal")


def convert_all(value: float, unit: str) -> dict:
    celsius = to_celsius(value, unit)
    return {u: from_celsius(celsius, u) for u in UNITS}


# ---------------------------- Session state ----------------------------
if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

# ------------------------------- Tampilan ------------------------------
st.title("🌡️ Konversi Satuan Suhu")
st.caption("Celcius • Fahrenheit • Kelvin • Reamur")

col1, col2 = st.columns([2, 1])
with col1:
    nilai = st.number_input("Masukkan nilai suhu", value=0.0, step=0.5, format="%.2f")
with col2:
    satuan = st.selectbox("Satuan asal", UNITS)

if st.button("Konversi", type="primary", use_container_width=True):
    celsius = to_celsius(nilai, satuan)

    if celsius < ABSOLUTE_ZERO_C:
        st.error(
            f"Suhu tidak valid: {nilai:.2f} {SYMBOL[satuan]} berada di bawah nol mutlak "
            f"(−273,15 °C / 0 K)."
        )
    else:
        hasil = convert_all(nilai, satuan)

        st.subheader("Hasil Konversi")
        c1, c2 = st.columns(2)
        c1.metric("Celcius", f"{hasil['Celcius']:.2f} °C")
        c2.metric("Fahrenheit", f"{hasil['Fahrenheit']:.2f} °F")
        c3, c4 = st.columns(2)
        c3.metric("Kelvin", f"{hasil['Kelvin']:.2f} K")
        c4.metric("Reamur", f"{hasil['Reamur']:.2f} °R")

        # Keterangan kondisi air (pada tekanan 1 atm)
        if celsius <= 0:
            st.info("❄️ Pada tekanan 1 atm, air berada pada/di bawah titik beku.")
        elif celsius >= 100:
            st.info("♨️ Pada tekanan 1 atm, air berada pada/di atas titik didih.")
        else:
            st.info("💧 Pada tekanan 1 atm, air berwujud cair.")

        # Simpan ke riwayat (maksimal 10 terakhir)
        st.session_state.riwayat.insert(
            0,
            {
                "Input": f"{nilai:.2f} {SYMBOL[satuan]}",
                "Celcius": round(hasil["Celcius"], 2),
                "Fahrenheit": round(hasil["Fahrenheit"], 2),
                "Kelvin": round(hasil["Kelvin"], 2),
                "Reamur": round(hasil["Reamur"], 2),
            },
        )
        st.session_state.riwayat = st.session_state.riwayat[:10]

# ------------------------------ Riwayat -------------------------------
if st.session_state.riwayat:
    st.divider()
    st.subheader("Riwayat Konversi")
    st.dataframe(pd.DataFrame(st.session_state.riwayat), use_container_width=True, hide_index=True)
    if st.button("Hapus riwayat"):
        st.session_state.riwayat = []
        st.rerun()

# ------------------------------- Rumus --------------------------------
st.divider()
with st.expander("📘 Rumus konversi"):
    rumus = pd.DataFrame(
        {
            "Dari": ["Celcius", "Celcius", "Celcius", "Fahrenheit", "Kelvin", "Reamur"],
            "Ke": ["Fahrenheit", "Kelvin", "Reamur", "Celcius", "Celcius", "Celcius"],
            "Rumus": [
                "°F = (°C × 9/5) + 32",
                "K = °C + 273,15",
                "°R = °C × 4/5",
                "°C = (°F − 32) × 5/9",
                "°C = K − 273,15",
                "°C = °R × 5/4",
            ],
        }
    )
    st.table(rumus)

with st.expander("📌 Titik acuan penting"):
    acuan = pd.DataFrame(
        {
            "Keterangan": ["Nol mutlak", "Titik beku air", "Titik didih air"],
            "Celcius": [-273.15, 0, 100],
            "Fahrenheit": [-459.67, 32, 212],
            "Kelvin": [0, 273.15, 373.15],
            "Reamur": [-218.52, 0, 80],
        }
    )
    st.table(acuan)

st.caption("Tugas PTI 12 • Dibuat dengan Python & Streamlit")
