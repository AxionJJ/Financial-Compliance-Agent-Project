from app.rules.risky_phrases import RISKY_PHRASES
from app.schemas.compliance import (
    AgentLog,
    ComplianceCheckResponse,
    DetectedRisk,
)


def check_compliance(text: str) -> ComplianceCheckResponse:
    detected_risks = detect_risky_phrases(text)
    risk_score = calculate_risk_score(detected_risks)
    risk_level = determine_risk_level(risk_score)
    rewrite_suggestion = generate_rewrite_suggestion(text, detected_risks)

    human_review_required = risk_level in ["HIGH", "MEDIUM"]

    return ComplianceCheckResponse(
        original_text=text,
        risk_level=risk_level,
        risk_score=risk_score,
        detected_risks=detected_risks,
        evidence=[],
        rewrite_suggestion=rewrite_suggestion,
        human_review_required=human_review_required,
        agent_logs=[
            AgentLog(
                agent_name="Rule Checker",
                status="SUCCESS",
                latency_ms=0,
            ),
            AgentLog(
                agent_name="Risk Judgment Agent",
                status="SUCCESS",
                latency_ms=0,
            ),
            AgentLog(
                agent_name="Rewrite Agent",
                status="SUCCESS",
                latency_ms=0,
            ),
        ],
    )


def detect_risky_phrases(text: str) -> list[DetectedRisk]:
    detected = []

    for risk_type, rule in RISKY_PHRASES.items():
        for phrase in rule["phrases"]:
            if phrase in text:
                detected.append(
                    DetectedRisk(
                        phrase=phrase,
                        risk_type=risk_type,
                        severity=rule["severity"],
                        reason=rule["reason"],
                    )
                )

    return detected


def calculate_risk_score(detected_risks: list[DetectedRisk]) -> int:
    if not detected_risks:
        return 10

    score = 0

    for risk in detected_risks:
        if risk.severity == "HIGH":
            score += 35
        elif risk.severity == "MEDIUM":
            score += 20
        else:
            score += 10

    return min(score, 100)


def determine_risk_level(risk_score: int) -> str:
    if risk_score >= 70:
        return "HIGH"
    if risk_score >= 40:
        return "MEDIUM"
    return "LOW"


def generate_rewrite_suggestion(
    text: str,
    detected_risks: list[DetectedRisk],
) -> str:
    if not detected_risks:
        return text

    risk_types = {risk.risk_type for risk in detected_risks}

    if "수익 보장 오인" in risk_types or "비교 우위 근거 부족" in risk_types:
        return (
            "해당 상품은 우대조건 충족 시 높은 금리를 제공받을 수 있으나, "
            "실제 적용 금리는 조건 충족 여부와 고객 상황에 따라 달라질 수 있습니다."
        )

    if "원금 보장 오인" in risk_types:
        return (
            "해당 상품은 상품 구조와 조건에 따라 손실 가능성이 달라질 수 있으므로, "
            "가입 전 약관과 상품설명서를 확인하시기 바랍니다."
        )

    if "과도한 권유" in risk_types:
        return (
            "해당 상품은 고객의 재무 상황, 가입 목적, 필요 조건을 고려하여 "
            "신중하게 검토한 후 선택할 수 있습니다."
        )

    return (
        "해당 표현은 고객에게 오인될 가능성이 있어, "
        "조건과 한계를 함께 설명하는 방식으로 수정하는 것이 권장됩니다."
    )