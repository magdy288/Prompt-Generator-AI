from typing import Dict, Any
import uuid
from loguru import logger

import core.logger

# -----------------------------
# Session Controller
# -----------------------------
class SessionController:
    """
    Manages multi-session state and thread_id lifecycle.
    Production-ready controller for LangGraph session memory.
    """

    def __init__(self):
        self.sessions: Dict[str, Dict[str, Any]] = {}

    def create_session(self) -> str:
        """Create a brand new session"""
        thread_id = str(uuid.uuid4())

        self.sessions[thread_id] = {
            "configurable": {
                "thread_id": thread_id
            }
        }

        logger.info(f"🆕 New session created → {thread_id}")
        return thread_id

    def get_config(self, thread_id: str) -> Dict[str, Any]:
        """Return config for an existing session"""
        if thread_id not in self.sessions:
            raise ValueError(f"Invalid session id: {thread_id}")

        return self.sessions[thread_id]

    def list_sessions(self):
        return list(self.sessions.keys())
    
    def count(self):
        return len(self.sessions)
    
    def close_session(self, thread_id: str):
        """Remove a session"""
        self.sessions.pop(thread_id, None)
        logger.info(f"🗑 Session closed → {thread_id}")
        
# 🔥 THIS IS THE GLOBAL SINGLETON
controller = SessionController()