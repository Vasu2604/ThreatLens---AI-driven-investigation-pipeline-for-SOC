from fastapi import FastAPI
from graph import build_graph
from models.schemas import FinalOutput

app = FastAPI()
graph = build_graph()


@app.post("/investigate", response_model=FinalOutput)
async def investigate(alert: dict):

    result = await graph.ainvoke({"alert": alert})

    output = FinalOutput(
        incident_type=result["classification"]["incident_type"],
        severity=result["classification"]["severity"],
        confidence=result["classification"]["confidence"],
        iocs_detected=result["iocs"],
        related_cves=result["cves"],
        mitre_techniques=result["mitre"]["mitre_techniques"],
        recommended_actions=result["remediation"]["recommended_actions"],
        supporting_documents=[d.metadata["id"] for d in result["docs"] if "id" in d.metadata],
    )

    return output