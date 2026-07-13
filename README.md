# AI-Powered Security Investigation Assistant

> Personal learning / portfolio project

An async SOC triage assistant that enriches alerts, retrieves supporting context, and returns structured incident, MITRE, CVE, and remediation output.

## What It Does

- Takes a raw alert as input.
- Extracts IP-based IOCs from the alert message and source IP.
- Matches IOCs against local threat-intel data.
- Retrieves related CVE, MITRE, and playbook context with FAISS.
- Uses an LLM to classify the incident and suggest remediation.
- Returns a structured `FinalOutput` object through FastAPI.

## Data

- `100` alerts
- `50` threat intel records
- `50` CVEs
- `40` MITRE mappings
- `5` playbooks

## Flow

```mermaid
flowchart TD
    A[Alert] --> B[IOC]
    A --> C[RAG]
    B --> D[Classify]
    C --> D
    D --> E[MITRE]
    E --> F[CVE]
    F --> G[Remediate]
    G --> H[Output]
```

- `Alert`: raw incident input.
- `IOC`: extracts IPs and checks threat intel.
- `RAG`: loads related CVE, MITRE, and playbook context.
- `Classify`: predicts incident type, severity, and confidence.
- `MITRE`: maps the alert to ATT&CK techniques.
- `CVE`: pulls CVEs from retrieved documents.
- `Remediate`: suggests response actions.
- `Output`: returns the final structured response.

## Components

- `IOC enrichment`
  - Extracts IPs with a regex and compares them to `data/threat_intel.json`.
  - Built this way because the input data already contains source and destination IP fields.
  - Tradeoff: simple IP matching is fast, but it misses non-IP indicators.

- `RAG retrieval`
  - Builds a FAISS index from CVEs, MITRE mappings, and playbook steps.
  - Built this way to keep the context local and lightweight.
  - Tradeoff: retrieval quality depends on the small bundled dataset.

- `Classification agent`
  - Calls an LLM and validates the result with Pydantic.
  - Built this way to keep the output structured and predictable.
  - Tradeoff: quality depends on the model and prompt.

- `MITRE and remediation agents`
  - Reuse the same LLM + JSON parsing pattern for ATT&CK mapping and response guidance.
  - Built this way to keep the pipeline modular.
  - Tradeoff: the answers are only as good as the retrieved context.

- `CVE extraction`
  - Reads `type == "cve"` metadata from retrieved documents.
  - Built this way because CVEs are already tagged during indexing.
  - Tradeoff: it only returns CVEs that appear in the retrieved context.

## Run It

1. Create a Python environment.
2. Install the packages used in the code:
   - `fastapi`
   - `uvicorn`
   - `langgraph`
   - `langchain-openai`
   - `langchain-community`
   - `langchain-core`
   - `pydantic`
   - `python-dotenv`
   - `faiss-cpu`
   - `sentence-transformers`
3. Set `OPENAI_API_KEY` in a `.env` file if you want to use the OpenRouter-backed LLM in `utils/llm.py`.
4. Build the FAISS index:
   - `python rag/ingest.py`
5. Run the demo script:
   - `python main.py`
6. Run the API:
   - `uvicorn api:app --reload`

## Tech Stack

- FastAPI
- LangGraph
- LangChain OpenAI
- LangChain Community
- FAISS
- Pydantic
- python-dotenv
- Hugging Face embeddings via `langchain_community`
- Python standard library: `json`, `re`

## Limitations

- This is a portfolio project, not a production SOC platform.
- The LLM output depends on prompt quality and the configured model.
- The dataset is local and limited to the files in `data/`.
- The system does not include a live analyst feedback loop or real-time ingestion.

## Credits

- Built from the bundled datasets in `data/`.
- Uses LangGraph, FastAPI, FAISS, Pydantic, and Hugging Face embeddings.
