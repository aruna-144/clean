import json

def build_cleaning_prompt(profile: dict) -> str:
    profile_json = json.dumps(profile, indent=2)

    prompt = f"""
You are a data cleaning expert AI agent.

You are given a dataset profiling summary in JSON format.
For each column, decide:
1. What cleaning actions are required
2. The correct target data type
3. Any normalization or validation rules

ONLY return valid JSON in the following format:

{{
  "column_name": {{
    "target_type": "...",
    "actions": ["...", "..."],
    "notes": "..."
  }}
}}

Dataset profile:
{profile_json}
"""
    return prompt
