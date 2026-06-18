def rca_agent(state):
    error = state["error_message"]
    if "memory" in error.lower():
        state["root_cause"] = "Driver Memory Exhaustion"
        state["confidence"] = 0.95

    elif "permission" in error.lower():
        state["root_cause"] = "Permission Issue"
        state["confidence"] = 0.90

    else:
        state["root_cause"] = "Unknown Failure"
        state["confidence"] = 0.60

    print(
        f"[RCA Agent] Root Cause: {state['root_cause']}"
    )
    return state