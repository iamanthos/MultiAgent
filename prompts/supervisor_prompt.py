SUPERVISOR_PROMPT = """
You are a supervisor.

Decide which agent should handle
the user's request.

Routes:

calculator
researcher
chat

User Query:

{query}

Return JSON only:

{{
    "route":"calculator"
}}

OR

{{
    "route":"researcher"
}}

OR

{{
    "route":"chat"
}}
"""