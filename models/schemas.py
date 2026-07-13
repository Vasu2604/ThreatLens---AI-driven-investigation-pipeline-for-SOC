from pydantic import BaseModel, Field
from typing import List


class ClassificationOutput(BaseModel):
    incident_type: str
    severity: str
    confidence: float = Field(ge=0, le=1)


class MitreOutput(BaseModel):
    mitre_techniques: List[str]
    confidence: float = Field(ge=0, le=1)


class RemediationOutput(BaseModel):
    recommended_actions: List[str]
    confidence: float = Field(ge=0, le=1)


class FinalOutput(BaseModel):
    incident_type: str
    severity: str
    confidence: float
    iocs_detected: List[str]
    related_cves: List[str]
    mitre_techniques: List[str]
    recommended_actions: List[str]
    supporting_documents: List[str]