from fastapi import FastAPI

app = FastAPI(
    title="Enterprise Agentic AI Platform",
    description="Enterprise AI platform for forecasting, pricing, and supply-chain intelligence.",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "enterprise-agentic-ai-platform",
        "version": "0.1.0",
    }