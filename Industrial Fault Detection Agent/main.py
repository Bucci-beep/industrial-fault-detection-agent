import os
import sys
from dotenv import load_dotenv

# 1. ALWAYS inject the path first before importing local modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 2. Now import your compiled graph safely
from src.graph import compiled_agent


def run_pipeline():
    print("🤖 Initializing Industrial Fault Detection Agent Pipeline...")

    # Test Payload: Simulating a turbine breach exceeding 180°C limit
    critical_telemetry = {
        "messages": [],
        "telemetry_data": {"temperature": 194.2, "vibration": 2.1},
        "anomalies_found": [],
        "criticality": "PENDING",
        "work_order_draft": {}
    }

    try:
        # 3. Invoke the safely imported agent
        result = compiled_agent.invoke(critical_telemetry)
        print("\n=== AGENT EXECUTION COMPLETED ===")
        print(f"Final Triage Assessment: {result['criticality']}")
        print(f"Action Scheduled:         {result['work_order_draft']}")
    except Exception as e:
        print(f"\n❌ Execution failed: {e}", file=sys.stderr)


if __name__ == "__main__":
    run_pipeline()