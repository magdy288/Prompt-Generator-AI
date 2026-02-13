from fastapi import APIRouter, HTTPException
from loguru import logger
import os, sys

# Add parent directory to path
module_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '.'))
if module_path not in sys.path:
    sys.path.append(module_path)

from services.session_manager import controller
from services.graph_runner import GraphRunner
from schemas import ChatRequest, ChatResponse
import core.logger

ai_router = APIRouter()
runner = GraphRunner()

# -----------------------------
# API Endpoints
# -----------------------------
@ai_router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        return runner.run(
            requirement=req.message,
            thread_id=req.session_id,
            new_session=req.new_session,
            max_iterations=req.max_iterations
        )
    except Exception as e:
        logger.exception("Chat failed")
        raise HTTPException(status_code=500, detail=str(e))

@ai_router.get("/health")
def health():
    return {"status": "ok", "sessions": controller.count()}

@ai_router.get("/sessions")
def list_sessions():
    return controller.list_sessions()

