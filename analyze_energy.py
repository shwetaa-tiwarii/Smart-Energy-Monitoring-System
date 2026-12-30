import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load our CSV dataset
df = pd.read_csv(
    r"C:\Users\Shweta Tiwari\energy_data_v2.csv"
)

print("\nSMART ENERGY DATA ANALYSIS")
print("=" * 40)

print("\nFirst 5 readings:")
print(df.head())

print("\nStatistical Summary:")
print(df.describe())

print("\nLatest Energy Consumption:")
print(df["Energy_kWh"].iloc[-1], "kWh")

print("\nAverage Voltage:", np.mean(df["Voltage"]), "V")
print("Average Current:", np.mean(df["Current"]), "A")
print("Average Power:", np.mean(df["Power"]), "W")

# Plot power readings
plt.figure(figsize=(10, 5))
plt.plot(df["Timestamp"], df["Power"], marker="o")
plt.title("Smart Energy Monitoring - Power Consumption")
plt.xlabel("Timestamp")
plt.ylabel("Power (W)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# Voltage Analysis
plt.figure(figsize=(10, 5))
plt.plot(df["Timestamp"], df["Voltage"], marker="o")
plt.title("Voltage Variation")
plt.xlabel("Timestamp")
plt.ylabel("Voltage (V)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# Current Analysis
plt.figure(figsize=(10, 5))
plt.plot(df["Timestamp"], df["Current"], marker="o")
plt.title("Current Variation")
plt.xlabel("Timestamp")
plt.ylabel("Current (A)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

print("\nENERGY CONSUMPTION REPORT")
print("=" * 40)

print("Total Readings:", len(df))

print("Average Voltage:", round(df["Voltage"].mean(), 2), "V")
print("Average Current:", round(df["Current"].mean(), 2), "A")
print("Average Power:", round(df["Power"].mean(), 2), "W")

print("Maximum Power:", round(df["Power"].max(), 2), "W")
print("Minimum Power:", round(df["Power"].min(), 2), "W")

print("Total Energy:", round(df["Energy_Wh"].iloc[-1], 4), "Wh")
print("Energy in kWh:", round(df["Energy_kWh"].iloc[-1], 6), "kWh")

# Electricity Cost Estimation

tariff = 8  # Example tariff in Rs per kWh

total_kwh = df["Energy_kWh"].iloc[-1]

estimated_cost = total_kwh * tariff

print("\nELECTRICITY COST ESTIMATION")
print("=" * 40)

print("Energy Consumed:", round(total_kwh, 6), "kWh")
print("Electricity Tariff: Rs.", tariff, "/kWh")
print("Estimated Cost: Rs.", round(estimated_cost, 4))