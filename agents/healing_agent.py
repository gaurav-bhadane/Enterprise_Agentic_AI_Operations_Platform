def healing_agent(state):
    root = state["root_cause"]
    if "Memory" in root:
        state["healing_action"] = "Retry Workflow"

    elif "Permission" in root:
        state["healing_action"] = "Validate IAM Access"

    else:
        state["healing_action"] = "Manual Investigation"

    print(
        f"[Healing Agent] Action: {state['healing_action']}"
    )
    return state