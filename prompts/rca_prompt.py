RCA_PROMPT = """
You are a Senior Data Engineering Incident Analyst.

Analyze the following pipeline failure.

Error Message:
{error_message}

Return:

1. Root Cause
2. Confidence Score (0-1)
3. Recommended Action

Keep response concise.
"""