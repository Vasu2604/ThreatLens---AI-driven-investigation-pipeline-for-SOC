def extract_cves(docs):
    cves = []
    for d in docs:
        if d.metadata.get("type") == "cve":
            cves.append(d.metadata.get("id"))
    return list(set(cves))