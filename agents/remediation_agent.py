from utils.llm import call_llm
from utils.parser import safe_json_parse
from models.schemas import RemediationOutput


async def remediation_agent(context):

    prompt = f"""
Provide remediation steps.

Context:
{context}

Return JSON:
{{
 "recommended_actions": [],
 "confidence": 0-1
}}
"""

    raw = await call_llm(prompt)
    parsed = safe_json_parse(raw)
    return RemediationOutput(**parsed).dict()