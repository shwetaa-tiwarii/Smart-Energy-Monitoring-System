import streamlit as st
import pandas as pd
import os
import time

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Smart Energy Monitor",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Smart Energy Monitoring System")
st.caption("IoT-Based Energy Monitoring and Analysis using ESP32")

# ---------------- SETTINGS ----------------

FILE_NAME = r"C:\Users\Shweta Tiwari\energy_data_v2.csv"

TARIFF = 8  # Example electricity tariff in Rs/kWh

# ---------------- LOAD DATA ----------------

if not os.path.exists(FILE_NAME):
    st.error("CSV file not found. Check the file path.")
    st.stop()

try:
    df = pd.read_csv(FILE_NAME)
except Exception as e:
    st.error(f"Could not read CSV file: {e}")
    st.stop()

if df.empty:
    st.warning("Waiting for energy readings...")
    st.stop()

# Convert timestamp
df["Timestamp"] = pd.to_datetime(
    df["Timestamp"],
    errors="coerce"
)

df = df.dropna(subset=["Timestamp"])

if df.empty:
    st.warning("No valid timestamp readings found.")
    st.stop()

latest = df.iloc[-1]

# ---------------- CURRENT READINGS ----------------

st.subheader("📊 Current Electrical Parameters")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Voltage",
    f'{latest["Voltage"]:.2f} V'
)

c2.metric(
    "Current",
    f'{latest["Current"]:.2f} A'
)

c3.metric(
    "Power",
    f'{latest["Power"]:.2f} W'
)

st.divider()

# ---------------- ENERGY CONSUMPTION ----------------

st.subheader("⚡ Energy Consumption")

c4, c5, c6 = st.columns(3)

total_wh = latest["Energy_Wh"]
total_kwh = latest["Energy_kWh"]

estimated_cost = total_kwh * TARIFF

c4.metric(
    "Total Energy",
    f"{total_wh:.3f} Wh"
)

c5.metric(
    "Energy in kWh",
    f"{total_kwh:.6f} kWh"
)

c6.metric(
    "Estimated Electricity Cost",
    f"₹{estimated_cost:.2f}"
)

st.caption(
    f"Illustrative tariff: ₹{TARIFF}/kWh"
)

st.divider()

# ---------------- STATISTICAL SUMMARY ----------------

st.subheader("📈 Statistical Analysis")

s1, s2, s3 = st.columns(3)

s1.metric(
    "Average Voltage",
    f'{df["Voltage"].mean():.2f} V'
)

s2.metric(
    "Average Current",
    f'{df["Current"].mean():.2f} A'
)

s3.metric(
    "Average Power",
    f'{df["Power"].mean():.2f} W'
)

s4, s5, s6 = st.columns(3)

s4.metric(
    "Maximum Power",
    f'{df["Power"].max():.2f} W'
)

s5.metric(
    "Minimum Power",
    f'{df["Power"].min():.2f} W'
)

s6.metric(
    "Total Readings",
    len(df)
)

st.divider()

# ---------------- GRAPHS ----------------

st.subheader("📉 Electrical Parameter Trends")

st.write("Power Consumption vs Time")
st.line_chart(
    df.set_index("Timestamp")["Power"]
)

st.write("Voltage Variation vs Time")
st.line_chart(
    df.set_index("Timestamp")["Voltage"]
)

st.write("Current Variation vs Time")
st.line_chart(
    df.set_index("Timestamp")["Current"]
)

st.divider()

# ---------------- RECENT READINGS ----------------

st.subheader("📋 Recent Energy Readings")

st.dataframe(
    df.tail(20),
    use_container_width=True
)

# ---------------- PROJECT INFORMATION ----------------

st.divider()

st.caption(
    "Smart Energy Monitoring System | ESP32 + MQTT + Python + Streamlit"
)

st.caption(
    "Note: Current readings are simulated using Wokwi potentiometers. "
    "Actual AC measurement requires a suitable physical energy meter."
)

# ---------------- AUTO REFRESH ----------------

time.sleep(5)
st.rerun()