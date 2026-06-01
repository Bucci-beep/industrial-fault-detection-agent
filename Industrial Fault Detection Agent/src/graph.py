from typing_extensions import Literal
from langchain_core.messages import HumanMessage, AIMessage
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END

from src.state import AgentState
from src.tools.analytical_engine import evaluate_machinery_metrics

# Initialize the LLM, we use llama-3.3-70b-versatile for complex industrial reasoning tasks
model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

# Define Node Behaviors
def triage_node(state: AgentState):
    """Evaluates raw telemetry and updates the state graph parameters."""
    data = state["telemetry_data"]

    # Run structural tool calculation
    analysis = evaluate_machinery_metrics(data["temperature"], data["vibration"])

    criticality = "HIGH" if analysis["status"] == "Anomaly" else "LOW"

    prompt = (
        f"The hardware telemetry scan completed. Status: {analysis['status']}. "
        f"Flags triggered: {analysis['flags']}. Contextually assess if an immediate "
        f"shutdown sequence is necessary or if standard log checking is sufficient."
    )

    llm_output = model.invoke([HumanMessage(content=prompt)])

    return {
        "anomalies_found": analysis["flags"],
        "criticality": criticality,
        "messages": [llm_output]
    }


def route_by_criticality(state: AgentState) -> Literal["human_override", "search_manuals"]:
    """Conditional routing edge."""
    if state["criticality"] == "HIGH":
        return "human_override"
    return "search_manuals"


def human_override_node(state: AgentState):
    """HITL node that halts execution for structural authorization."""
    msg = AIMessage(
        content="CRITICAL TRIPPED: Initiating asset isolation. Pushing alert to on-site engineering dashboards.")
    return {
        "messages": [msg],
        "work_order_draft": {"action": "EMERGENCY_SHUTDOWN", "urgency": "IMMEDIATE"}
    }


def search_manuals_node(state: AgentState):
    """Nominal handling node."""
    msg = AIMessage(content="Telemetry within nominal parameters. Logging routine operational data.")
    return {
        "messages": [msg],
        "work_order_draft": {"action": "ROUTINE_MONITORING", "urgency": "LOW"}
    }


# Assemble Graph
workflow = StateGraph(AgentState)

workflow.add_node("triage", triage_node)
workflow.add_node("human_override", human_override_node)
workflow.add_node("search_manuals", search_manuals_node)

workflow.add_edge(START, "triage")
workflow.add_conditional_edges(
    "triage",
    route_by_criticality,
    {
        "human_override": "human_override",
        "search_manuals": "search_manuals"
    }
)
workflow.add_edge("human_override", END)
workflow.add_edge("search_manuals", END)

# Compile graph app
compiled_agent = workflow.compile()