import paho.mqtt.client as mqtt
import csv
import json
import time
from datetime import datetime

BROKER = "test.mosquitto.org"
PORT = 1883
TOPIC = "smart_energy_monitor/demo_20261228/readings"

FILE_NAME = "energy_data_v2.csv"

total_energy_wh = 0.0
previous_power = None
previous_time = None

with open(FILE_NAME, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Timestamp",
        "Voltage",
        "Current",
        "Power",
        "Interval_s",
        "Energy_Wh",
        "Energy_kWh"
    ])

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Connected to MQTT!")
        client.subscribe(TOPIC)
        print("Recording energy readings...")

def on_message(client, userdata, message):
    global total_energy_wh, previous_power, previous_time

    try:
        readings = json.loads(message.payload.decode())

        voltage = float(readings["voltage"])
        current = float(readings["current"])
        power = float(readings["power"])

        now = time.monotonic()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

        interval = 0.0
        if previous_time is not None:
            interval = now - previous_time
            average_power = (previous_power + power) / 2
            total_energy_wh += average_power * interval / 3600

        previous_power = power
        previous_time = now

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                timestamp,
                voltage,
                current,
                power,
                round(interval, 4),
                round(total_energy_wh, 6),
                round(total_energy_wh / 1000, 9)
            ])

        print("Saved:", timestamp, "| Energy:", round(total_energy_wh, 6), "Wh")

    except Exception as e:
        print("Error:", e)

client = mqtt.Client(
    mqtt.CallbackAPIVersion.VERSION2
)

client.on_connect = on_connect
client.on_message = on_message

print("Connecting to MQTT broker...")
client.connect(BROKER, PORT, 60)
client.loop_forever()