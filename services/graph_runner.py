from typing import Optional, Dict, Any
from loguru import logger
import os
import sys

from sympy import true

# Add parent directory to path
module_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if module_path not in sys.path:
    sys.path.append(module_path)
    
from services.session_manager import controller
from graph.graph import generate_graph
from core.config import settings
import core.logger


# -----------------------------
# Graph Execution Engine
# -----------------------------
class GraphRunner:
    """
    Clean orchestration layer for LangGraph execution.
    """
    def __init__(self):
        self.app = generate_graph()

    def run(
        self,
        requirement: str,
        thread_id: Optional[str] = None,
        new_session: bool = False,
        max_iterations: int = settings.MAX_ITERATIONS
    ) -> Dict[str, Any]:
        """
        Execute agent with:
          - Existing session
          - OR new session

        Returns:
            {
              answer,
              session_id,
              score,
              history
            }
        """
        # 1. Determine Session Strategy
        if new_session or not thread_id:
            thread_id = controller.create_session()
            is_fresh_start = True
        else:
            is_fresh_start = False

        # 2. Get Config (MemorySaver needs this to find the checkpoint)
        try:
            config = controller.get_config(thread_id)
        except ValueError:
            # Fallback: If user provided an invalid thread_id, create a new one
            logger.warning(f"Session {thread_id} not found. Creating new session.")
            thread_id = controller.create_session()
            config = controller.get_config(thread_id)
            is_fresh_start = True
        
        # 3. Construct Inputs
        # We always set the new requirement and reset iteration count for this specific run cycle.   
        inputs = {
            'requirement': requirement,
            'iteration_count': 0,
            'max_iterations': max_iterations
        }
        
        # CRITICAL FIX: Only wipe 'history' if it's a completely new session.
        # If it's an existing session, we omit 'history' from inputs so LangGraph
        # loads the existing history from the checkpoint (MemorySaver).
        if is_fresh_start:
            inputs['history'] = []
            
        logger.info(f"▶ Running graph | session={thread_id} | fresh_start={is_fresh_start}")

        try:
            # Invoke will merge 'inputs' into the current state.
            # If history was excluded from inputs, the old history remains in state.
            self.app.invoke(inputs, config=config)
            
            # Retrieve the final state after execution
            final_state = self.app.get_state(config)

        except Exception as e:
            logger.exception('Graph execution failed')
            raise e

        return {
            'answer': final_state.values.get('generated_prompt', "No output generated"),
            'session_id': thread_id,
            'score': final_state.values.get('critique_score', 0),
            'history': final_state.values.get('history', [])
        }