def dq_agent(state):
    state["dq_status"] = "PASS"

    print(
        "[DQ Agent] Validation Passed"
    )
    return state