import streamlit as st
from streamlit_extras.colored_header import colored_header
from streamlit_extras.add_vertical_space import add_vertical_space

# --- App Config ---
st.set_page_config(page_title="Forex Option Calculator", page_icon="💱", layout="centered")

# --- Styling ---
st.markdown(
    """
    <style>
        .main { background-color: #f7f9fc; }
        .stButton>button { background-color:#007bff !important; color:white !important; padding:0.6rem 1.2rem; border-radius:8px; }
        .stNumberInput>div>input { border-radius:8px !important; }
    </style>
    """,
    unsafe_allow_html=True
)

# --- Header ---
colored_header(
    label="Forex Market Calculator", description="Live USD/INR conversion + Option Pricing Tool", color_name="blue-70"
)
add_vertical_space(1)

# --- Menu ---
menu = st.radio("Select Tool", ["USD/INR Converter", "Option Calculator"], horizontal=True)

# =========================================================
# 1. USD/INR CONVERTER
# =========================================================
if menu == "USD/INR Converter":
    st.markdown("## 💵 USD ⇄ INR Converter")

    usd = st.number_input("Enter Amount in USD", min_value=0.0, value=1.0)
    rate = st.number_input("USD/INR Exchange Rate", min_value=0.0, value=83.0, step=0.1)

    if st.button("Convert ➡️"):
        inr = usd * rate
        st.success(f"### 🇮🇳 INR Value: **₹{inr:,.2f}**")

# =========================================================
# 2. OPTION CALCULATOR (Black–Scholes)
# =========================================================
else:
    st.markdown("## 📈 Forex Option Calculator (Black–Scholes)")

    import math

    # Inputs
    spot = st.number_input("Spot Price (USD/INR)", value=83.0)
    strike = st.number_input("Strike Price", value=83.0)
    rate_rf = st.number_input("Risk-free Interest Rate (%)", value=5.0)
    vol = st.number_input("Volatility (%)", value=10.0)
    time = st.number_input("Time to Expiry (Years)", value=1.0)
    opt_type = st.selectbox("Option Type", ["Call", "Put"])

    # Black-Scholes Calculation
    def black_scholes(spot, strike, r, vol, t, type):
        vol = vol / 100
        r = r / 100
        d1 = (math.log(spot/strike) + (r + 0.5*vol**2)*t) / (vol*math.sqrt(t))
        d2 = d1 - vol * math.sqrt(t)
        from math import erf, sqrt
        N = lambda x: 0.5 * (1 + erf(x / math.sqrt(2)))
        if type == "Call":
            return spot*N(d1) - strike*math.exp(-r*t)*N(d2)
        else:
            return strike*math.exp(-r*t)*N(-d2) - spot*N(-d1)

    if st.button("Calculate Option Price 💡"):
        price = black_scholes(spot, strike, rate_rf, vol, time, opt_type)
        st.success(f"### 💰 {opt_type} Option Price: **₹{price:,.4f}**")

# --- Footer ---
st.markdown("---")
st.markdown(
    """
    **📌 Deployment Instructions (Streamlit Cloud):**
    1. Add this file as `app.py` in your GitHub repo.
    2. Deploy using share.streamlit.io.
    """
)
