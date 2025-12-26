from profiling import generate_profile
from llm_prompt import build_cleaning_prompt
from llm_client import call_llm
import json

profile = generate_profile("candidate.csv")

prompt = build_cleaning_prompt(profile)

llm_response = call_llm(prompt)
cleaning_plan = json.loads(llm_response)

print(cleaning_plan)
