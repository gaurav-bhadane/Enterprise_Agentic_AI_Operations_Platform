from database.incident_repository import save_incident

def notification_agent(state):

    state["final_status"] = "RESOLVED"
    print("\n" + "=" * 60)
    print("INCIDENT REPORT")
    print("=" * 60)
    print(f"Incident ID     : {state['incident_id']}")
    print(f"Job Name        : {state['job_name']}")
    print(f"Root Cause      : {state['root_cause']}")
    print(f"Confidence      : {state['confidence']}")
    print(f"DQ Status       : {state['dq_status']}")
    print(f"Healing Action  : {state['healing_action']}")
    print(f"Final Status    : {state['final_status']}")
    print("=" * 60)
    save_incident(state)
    return state