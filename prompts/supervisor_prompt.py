SUPERVISOR_PROMPT = """
You are a supervisor.

The user task is:

{query}

Return JSON only:

{{
    "task":"research"
}}
"""