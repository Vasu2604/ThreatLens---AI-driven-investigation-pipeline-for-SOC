from utils.llm import call_llm
from utils.parser import safe_json_parse
from models.schemas import MitreOutput


async def mitre_agent(context):

    prompt = f"""
Map attack to MITRE ATT&CK.

Context:
{context}

Return JSON:
{{
 "mitre_techniques": [],
 "confidence": 0-1
}}
"""

    raw = await call_llm(prompt)
    parsed = safe_json_parse(raw)
    return MitreOutput(**parsed).dict()