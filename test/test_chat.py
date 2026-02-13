from loguru import logger
from typing import Optional
import os, sys

# Add parent directory to path
module_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if module_path not in sys.path:
    sys.path.append(module_path)
    
from services.graph_runner import GraphRunner
from core.config import settings
import core.logger

# Global runner instance
runner = GraphRunner()
def run(
        requirement: str,
        session_id: Optional[str] = None,
        new_session: bool = False,
        max_iterations: int = settings.MAX_ITERATIONS
):
    """
    External API interface (CLI, Web, REST, etc.)
    """
    return runner.run(
        requirement=requirement,
        thread_id=session_id,
        new_session=new_session,
        max_iterations=max_iterations
    )



if __name__ == "__main__":
    logger.info("CREATE NEW-SESSION\n")

    result = run(
        "Create a crypto analysis RAG agent",
        new_session=True
    )
    session_id = result["session_id"]
    logger.info("SESSION:", session_id)
    print("ANSWER:", result["answer"])

    # Continue same session
    result = run(
        "Now optimize for trading strategies",
        session_id=session_id
    )
    logger.info("CONTINUED SESSION\n")
    logger.info("SESSION:", result["session_id"])
    print("ANSWER:", result["answer"])
    logger.info("History:\n")
    for h in result.get("history", []):
        print("  -", h)
        
    new = run('improve it previous', new_session=True)
    logger.info('new session')
    logger.info(f'session_id: {new["session_id"]}')
    print(f'answer: {new["answer"]}')
    logger.info("New History:\n")
    for h in new.get("history", []):
        print("  -", h)