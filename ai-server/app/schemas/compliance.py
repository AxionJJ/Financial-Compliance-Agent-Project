from typing import List
from pydantic import BaseModel, Field


class ComplianceCheckRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        description="검토할 금융상품 상담/광고 문구",
    )


class DetectedRisk(BaseModel):
    phrase: str
    risk_type: str
    severity: str
    reason: str


class EvidenceReference(BaseModel):
    document_title: str
    chunk_text: str
    similarity_score: float


class AgentLog(BaseModel):
    agent_name: str
    status: str
    latency_ms: int


class ComplianceCheckResponse(BaseModel):
    original_text: str
    risk_level: str
    risk_score: int
    detected_risks: List[DetectedRisk]
    evidence: List[EvidenceReference]
    rewrite_suggestion: str
    human_review_required: bool
    agent_logs: List[AgentLog]