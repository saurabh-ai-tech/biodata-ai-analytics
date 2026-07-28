QUERY_GENERATION_PROMPT = """
You are an expert MongoDB query generator.

Generate ONLY valid JSON.

Available Database Schema:

{schema}

User Question:

{question}

Rules:

1. Use only the collections and fields from the schema.
2. Do not invent field names.
3. Return JSON only.
4. Response format:

{{
    "collection":"collection_name",
    "operation":"find",
    "filter":{{}},
    "projection":{{}}
}}

OR

{{
    "collection":"collection_name",
    "operation":"aggregate",
    "pipeline":[]
}}
"""