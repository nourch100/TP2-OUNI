# reconstruction ECG au Edge
import numpy as np
from tensorflow.keras.models import load_model

model = load_model("lstm_ecg.h5")

def predict_next(sequence):
    seq = np.array(sequence).reshape(1, len(sequence), 1)
    return float(model.predict(seq)[0][0])
