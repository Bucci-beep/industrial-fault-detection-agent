from src.config import TEMP_THRESHOLD, VIBRATION_THRESHOLD

from src.config import TEMP_THRESHOLD, VIBRATION_THRESHOLD

def evaluate_machinery_metrics(temperature: float, vibration: float) -> dict:
    """
    Analyzes real-time sensor streams against safe operational bounds.
    Includes production-minded telemetry validation and system logging.
    """
    # 1. Edge-Case Validation: Ensure data streams are physically possible
    if not isinstance(temperature, (int, float)) or not isinstance(vibration, (int, float)):
        raise TypeError("Telemetry data streams must be numerical values.")

    if temperature < -273.15 or vibration < 0:
        raise ValueError("Physically impossible sensor readings detected. Telemetry corrupted.")

    print(f"[TELEMETRY INGESTION] Processing Core Temp: {temperature}°C | Vibration: {vibration} mm/s")

def evaluate_machinery_metrics(temperature: float, vibration: float) -> dict:
    """
    Analyzes real-time sensor streams against safe operational bounds.
    Used to flag anomalies before LLM reasoning layers process the state.
    """
    status = "Normal"
    flags = []

    if temperature > TEMP_THRESHOLD:
        status = "Anomaly"
        flags.append(f"High Temperature Exceedance ({temperature}°C)")

    if vibration > VIBRATION_THRESHOLD:
        status = "Anomaly"
        flags.append(f"High Vibration Spike ({vibration} mm/s)")

    return {
        "status": status,
        "flags": flags,
        "metrics": {"temp": temperature, "vib": vibration}
    }