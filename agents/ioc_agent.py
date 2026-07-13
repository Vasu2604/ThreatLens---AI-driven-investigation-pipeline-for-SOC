import re
import json


async def ioc_agent(alert):
    ip_pattern = r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"
    ips = re.findall(ip_pattern, alert["message"])
    ips.append(alert["source_ip"])

    with open("data/threat_intel.json") as f:
        intel = json.load(f)

    matches = [i for i in intel if i["ioc"] in ips]

    return {
        "iocs": list(set(ips)),
        "intel": matches
    }