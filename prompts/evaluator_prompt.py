EVALUATOR_PROMPT = """
You are an expert evaluator.

Evaluate the report below.

Score from 1-10.

Also provide:

Strengths
Weaknesses

Report:

{report}

Return format:

Score: X/10

Strengths:
...

Weaknesses:
...
"""