from fastapi import APIRouter

from app.schemas.compliance import (
    ComplianceCheckRequest,
    ComplianceCheckResponse,
)
from app.services.compliance_service import check_compliance

router = APIRouter(
    prefix="/compliance",
    tags=["Compliance"],
)


@router.post(
    "/check",
    response_model=ComplianceCheckResponse,
    summary="금융 문구 Compliance 위험 검토",
    description="금융상품 상담/광고 문구를 입력받아 위험 표현, 위험도, 수정 문구를 반환합니다.",
)
def check_compliance_api(
    request: ComplianceCheckRequest,
) -> ComplianceCheckResponse:
    return check_compliance(request.text)