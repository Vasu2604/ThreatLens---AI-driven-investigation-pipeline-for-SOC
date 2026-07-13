from utils.llm import call_llm
from utils.parser import safe_json_parse
from models.schemas import ClassificationOutput


async def classify_agent(alert, context):

    prompt = f"""
You are a SOC analyst.

Alert:
{alert}

Context:
{context}

Return STRICT JSON:
{{
 "incident_type": "...",
 "severity": "low|medium|high|critical",
 "confidence": 0-1
}}
"""

    raw = await call_llm(prompt)
    parsed = safe_json_parse(raw)
    return ClassificationOutput(**parsed).dict()