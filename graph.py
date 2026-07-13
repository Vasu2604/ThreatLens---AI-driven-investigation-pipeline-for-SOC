from langgraph.graph import StateGraph
from typing import TypedDict

from agents.ioc_agent import ioc_agent
from agents.classification_agent import classify_agent
from agents.mitre_agent import mitre_agent
from agents.remediation_agent import remediation_agent
from rag.retriever import get_retriever
from utils.cve_extractor import extract_cves


class State(TypedDict):
    alert: dict
    iocs: list
    intel: list
    docs: list
    classification: dict
    mitre: dict
    remediation: dict
    cves: list


retriever = get_retriever()


async def ioc_node(state):
    return await ioc_agent(state["alert"])


async def rag_node(state):
    # docs = retriever.get_relevant_documents(str(state["alert"]))
    docs = await retriever.ainvoke(str(state["alert"]))
    return {"docs": docs}


async def classify_node(state):
    return {
        "classification": await classify_agent(state["alert"], state["docs"])
    }


async def mitre_node(state):
    return {"mitre": await mitre_agent(state["docs"])}


async def remediation_node(state):
    return {"remediation": await remediation_agent(state["docs"])}


async def cve_node(state):
    return {"cves": extract_cves(state["docs"])}


def build_graph():
    g = StateGraph(State)

    g.add_node("ioc", ioc_node)
    g.add_node("rag", rag_node)
    g.add_node("classify", classify_node)
    g.add_node("mitre", mitre_node)
    g.add_node("remediation", remediation_node)
    g.add_node("cve", cve_node)

    g.set_entry_point("ioc")

    g.add_edge("ioc", "rag")
    g.add_edge("rag", "classify")
    g.add_edge("classify", "mitre")
    g.add_edge("mitre", "cve")
    g.add_edge("cve", "remediation")

    return g.compile()