from langgraph.graph import StateGraph
from graph.state import IncidentState
from agents.monitoring_agent import monitoring_agent
from agents.rca_agent import rca_agent
from agents.dq_agent import dq_agent
from agents.healing_agent import healing_agent
from agents.notification_agent import notification_agent


builder = StateGraph(IncidentState)

builder.add_node(
    "monitoring",
    monitoring_agent
)

builder.add_node(
    "rca",
    rca_agent
)

builder.add_node(
    "dq",
    dq_agent
)

builder.add_node(
    "healing",
    healing_agent
)

builder.add_node(
    "notification",
    notification_agent
)

builder.set_entry_point(
    "monitoring"
)

builder.add_edge(
    "monitoring",
    "rca"
)

builder.add_edge(
    "rca",
    "dq"
)

builder.add_edge(
    "dq",
    "healing"
)

builder.add_edge(
    "healing",
    "notification"
)

graph = builder.compile()