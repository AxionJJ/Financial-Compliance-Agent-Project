from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.compliance import router as compliance_router

app = FastAPI(
    title="Financial Compliance Agent API",
    description="금융상품 상담/광고 문구의 Compliance 위험을 검토하는 AI Agent 서버",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
        "http://localhost:8080",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "financial-compliance-agent-ai-server",
    }


app.include_router(compliance_router)