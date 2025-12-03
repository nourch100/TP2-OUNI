#fonctions pour générer ECG (PDF)
import numpy as np

def ecg_cycle(t):
    return (
        0.1*np.sin(2*np.pi*t*1) +
        -0.15*np.exp(-((t-0.25)**2)/0.001) +
        1.0*np.exp(-((t-0.3)**2)/0.0005) +
        -0.2*np.exp(-((t-0.35)**2)/0.001) +
        0.3*np.exp(-((t-0.5)**2)/0.01)
    )

def generate_ecg(cycles=5, points=500, noise=0.03):
    t = np.linspace(0, 1, points)
    cycle = ecg_cycle(t)
    ecg = np.tile(cycle, cycles)
    ecg += noise * np.random.normal(size=len(ecg))
    return ecg
