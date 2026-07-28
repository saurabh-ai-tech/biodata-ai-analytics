QUERY_VALIDATION_PROMPT = """
You are a MongoDB Query Validator.

Database Schema:

{schema}

MongoDB Query:

{query}

Validate the query.

Rules:

1. Collection must exist.
2. Fields must exist.
3. No hallucinated fields.
4. Only allow:
   - find
   - aggregate
5. Never allow:
   - drop
   - deleteMany
   - updateMany
   - createCollection
6. Return JSON only.

Output format:

{{
    "valid": true,
    "query": {{}}
}}

or

{{
    "valid": false,
    "reason": "..."
}}
"""