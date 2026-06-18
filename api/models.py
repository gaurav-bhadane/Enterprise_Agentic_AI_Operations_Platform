from pydantic import BaseModel


class IncidentRequest(BaseModel):

    job_id: str

    job_name: str

    error_message: str


class SearchRequest(BaseModel):

    query: str