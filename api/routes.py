from fastapi import APIRouter

from api.models import (
    IncidentRequest,
    SearchRequest
)

from graph.workflow import graph

from vector_store.search import (
    search_incident
)

from database.incident_repository import (
    get_all_incidents
)

router = APIRouter()


@router.post("/incident")
def create_incident(
    request: IncidentRequest
):

    incident = {

        "job_id": request.job_id,

        "job_name": request.job_name,

        "status": "FAILED",

        "error_message": request.error_message

    }

    result = graph.invoke(
        incident
    )

    return result


@router.get("/incidents")
def fetch_incidents():

    rows = get_all_incidents()

    return rows


@router.post("/search")
def search_similar_incident(
    request: SearchRequest
):

    result = search_incident(
        request.query
    )

    return result