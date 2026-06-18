from graph.workflow import graph

incident = {

    "job_id": "JOB001",

    "job_name": "sales_pipeline",

    "status": "FAILED",

    "error_message":
        "Schema mismatch detected"

}

graph.invoke(incident)


"""
Sample Incident Error Message: ["Executor Out Of Memory","Permission denied while accessing S3","Schema mismatch detected"]
"""