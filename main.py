import json
from graph import build_graph


def run():
    with open("data/alerts.json") as f:
        alerts = json.load(f)

    app = build_graph()

    for alert in alerts[:3]:
        result = app.invoke({"alert": alert})

        output = {
            "incident_type": result["classification"]["incident_type"],
            "severity": result["classification"]["severity"],
            "iocs_detected": result["iocs"],
            "related_cves": [],
            "mitre_techniques": result["mitre"]["mitre_techniques"],
            "recommended_actions": result["remediation"]["recommended_actions"],
            "supporting_documents": [d.metadata for d in result["docs"]],
        }

        print(json.dumps(output, indent=2))


if __name__ == "__main__":
    run()