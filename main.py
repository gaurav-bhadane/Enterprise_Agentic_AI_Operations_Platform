from graph.workflow import graph

incident = {

    "job_id": "JOB001",

    "job_name": "sales_ingestion_pipeline",

    "status": "FAILED",

    "error_message": "Driver Memory Error"

}

graph.invoke(incident)