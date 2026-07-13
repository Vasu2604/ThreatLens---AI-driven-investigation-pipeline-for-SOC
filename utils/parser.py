import json


def safe_json_parse(text: str):
    try:
        return json.loads(text)
    except Exception:
        # fallback: try to extract JSON substring
        start = text.find("{")
        end = text.rfind("}") + 1
        if start != -1 and end != -1:
            return json.loads(text[start:end])
        raise ValueError("Invalid JSON from LLM")