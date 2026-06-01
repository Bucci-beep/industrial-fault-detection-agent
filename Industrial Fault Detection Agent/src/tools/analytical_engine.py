from src.config import TEMP_THRESHOLD, VIBRATION_THRESHOLD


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