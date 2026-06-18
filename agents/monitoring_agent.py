import uuid


def monitoring_agent(state):
    state["incident_id"] = str(uuid.uuid4())
    state["severity"] = "HIGH"
    print(
        f"\n[Monitoring Agent] Incident Created: {state['incident_id']}"
    )
    return state