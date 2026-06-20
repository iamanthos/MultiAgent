AGGREGATOR_PROMPT = """
Combine all agent outputs into one report.

Research Agent:

{research}

Finance Agent:

{finance}

RAG Agent:

{rag}

Create a professional final report.
"""