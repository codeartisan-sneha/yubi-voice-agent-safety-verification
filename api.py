
from fastapi import FastAPI, HTTPException
from src.audit_engine import run_audit

app = FastAPI(
    title="AI Voice Agent Safety API",
    description="API for auditing AI voice agent conversations",
    version="1.0.0"
)

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Voice Agent Safety API is running"
    }

@app.get("/audit")
def get_all_audits():
    results = run_audit()
    return {
        "total_conversations": len(results),
        "results": results
    }

@app.get("/audit/{conversation_id}")
def get_single_audit(conversation_id: str):
    results = run_audit()

    for result in results:
        if result["conversation_id"] == conversation_id:
            return result

    raise HTTPException(
        status_code=404,
        detail=f"Conversation {conversation_id} not found"
    )
