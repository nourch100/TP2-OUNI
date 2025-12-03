# programme du capteur (publish MQTT) génère un ECG et réduit l'échantillonnage
import time
import paho.mqtt.client as mqtt
from ecg_generator import generate_ecg

BROKER = "localhost"
TOPIC = "ecg/raw"

# Connection au broker MQTT
client = mqtt.Client()
client.connect(BROKER)

# Génération du signal ECG
ecg = generate_ecg(cycles=5, points=500)

sampling_factor = 20   # ESSAYE aussi sampling_factor = 5

for value in ecg[::sampling_factor]:
    client.publish(TOPIC, str(value))
    time.sleep(0.02)  # simulate 50Hz sampling
