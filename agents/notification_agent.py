def notification_agent(state):

    state["final_status"] = "RESOLVED"

    save_incident(state)

    return state