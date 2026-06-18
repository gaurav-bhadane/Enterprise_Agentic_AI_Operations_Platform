from vector_store.search import search_incident


def rca_agent(state):

    error_message = state["error_message"]

    incident = search_incident(
        error_message
    )

    state["root_cause"] = \
        incident["root_cause"]

    state["confidence"] = 0.90

    state["healing_action"] = \
        incident["action"]

    print()

    print("[RCA Agent]")

    print(
        f"Root Cause: {state['root_cause']}"
    )

    print(
        f"Suggested Action: {state['healing_action']}"
    )

    return state