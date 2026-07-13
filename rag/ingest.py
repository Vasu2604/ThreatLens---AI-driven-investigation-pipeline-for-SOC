import json
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document

from dotenv import load_dotenv
import os

load_dotenv()

# embeddings = OpenAIEmbeddings(api_key=os.getenv("OPENAI_API_KEY"))
from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)


def load(path):
    with open(path) as f:
        return json.load(f)


def build_index():
    docs = []

    # CVE chunking
    for cve in load("data/cve_data.json"):
        docs.append(Document(
            page_content=f"{cve['cve_id']} {cve['description']}",
            metadata={"type": "cve", "id": cve["cve_id"]}
        ))

    # MITRE chunking
    for m in load("data/mitre_mapping.json"):
        docs.append(Document(
            page_content=f"{m['technique_id']} {m['name']}",
            metadata={"type": "mitre", "id": m["technique_id"]}
        ))

    # Playbook chunking (step-level)
    for p in load("data/playbooks.json"):
        for step in p["steps"]:
            docs.append(Document(
                page_content=step,
                metadata={"type": "playbook", "incident": p["incident_type"]}
            ))

    db = FAISS.from_documents(docs, embeddings)
    db.save_local("faiss_index")


if __name__ == "__main__":
    build_index()