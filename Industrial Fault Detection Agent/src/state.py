from typing import TypedDict, List, Dict, Any
from langchain_core.messages import BaseMessage

class AgentState(TypedDict):
    messages: List[BaseMessage]
    telemetry_data: Dict[str, Any]
    anomalies_found: List[str]
    criticality: str
    work_order_draft: Dict[str, Any]