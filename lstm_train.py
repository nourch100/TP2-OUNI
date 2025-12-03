# entraînement du modèle LSTM Ce modèle apprend à prédire le prochain point du signal ECG → intelligence au Edge.
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from ecg_generator import generate_ecg

# Générer un long ECG pour l'entraînement
signal = generate_ecg(cycles=10, points=500)

sequence_length = 50

X, y = [], []
for i in range(len(signal) - sequence_length):
    X.append(signal[i : i + sequence_length])
    y.append(signal[i + sequence_length])

X = np.array(X).reshape(-1, sequence_length, 1)
y = np.array(y)

model = Sequential([
    LSTM(64, input_shape=(sequence_length, 1)),
    Dense(1)
])

model.compile(optimizer="adam", loss="mse")
model.fit(X, y, epochs=10, batch_size=32)

model.save("lstm_ecg.keras")
print("Modèle LSTM sauvegardé.")
