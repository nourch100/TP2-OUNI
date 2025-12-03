import paho.mqtt.client as mqtt
import matplotlib.pyplot as plt

received = []
update_counter = 0    # compteur pour limiter les mises à jour

def on_message(client, userdata, msg):
    global update_counter
    value = float(msg.payload.decode())
    received.append(value)

    update_counter += 1

    # ❗ Ne pas redessiner à chaque point → seulement toutes les 5 réceptions
    if update_counter % 5 != 0:
        return

    plt.clf()
    plt.plot(received)
    plt.title("Signal ECG reçu (Edge)")
    plt.xlabel("Samples")
    plt.ylabel("Amplitude")
    plt.pause(0.001)  # pause très courte

client = mqtt.Client()
client.on_message = on_message

client.connect("localhost")
client.subscribe("ecg/raw")

plt.ion()
plt.figure("ECG Edge")
client.loop_forever()
