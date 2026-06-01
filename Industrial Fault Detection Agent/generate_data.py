import os
import numpy as np
import pandas as pd


def generate_industrial_telemetry(timesteps=100):
    """Generates synthetic turbofan engine telemetry with an engineered degradation trend."""
    np.random.seed(42)

    # 1. Base stable signals with random Gaussian noise
    time_cycles = np.arange(1, timesteps + 1)
    temperature = 150.0 + np.random.normal(0, 2.0, timesteps)  # Baseline ~150°C
    vibration = 2.0 + np.random.normal(0, 0.3, timesteps)  # Baseline ~2.0 mm/s

    # 2. Inject an exponential degradation trend starting at cycle 70
    degradation_start = 70
    for i in range(timesteps):
        if time_cycles[i] > degradation_start:
            # Scale factor increases as time goes on
            factor = (time_cycles[i] - degradation_start) ** 1.5
            temperature[i] += factor * 0.8  # Temperature starts climbing
            vibration[i] += factor * 0.12  # Vibration starts spiking

    # 3. Compile into a clean DataFrame
    df = pd.DataFrame({
        "cycle": time_cycles,
        "temperature": np.round(temperature, 2),
        "vibration": np.round(vibration, 2),
        "status": ["Normal" if c <= degradation_start else "Degraded" for c in time_cycles]
    })

    # Create directory if it doesn't exist and save
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/telemetry_snapshot.csv", index=False)
    print("✅ Synthetic telemetry data successfully generated at 'data/raw/telemetry_snapshot.csv'!")


if __name__ == "__main__":
    generate_industrial_telemetry()