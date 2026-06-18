from fastapi import FastAPI

from api.routes import router

app = FastAPI(

    title="Enterprise Agentic AI Operations Platform",

    description="""
    AI-powered incident management platform
    with vector search, memory, and
    workflow orchestration.
    """,

    version="1.0.0"

)

app.include_router(router)