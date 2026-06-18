from typing import TypedDict, Optional

class IncidentState(TypedDict, total=False):

    incident_id: str
    job_id: str
    job_name: str
    status: str
    error_message: str

    severity: str
    root_cause: str
    confidence: float
    dq_status: str
    healing_action: str
    final_status: str