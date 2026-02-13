from prompts.generator import generator_prompt
from loguru import logger

from graph.state import AgentState
from services.llm_service import llm
from core.config import settings
import core.logger

def generate_initial_prompt(state: AgentState):
    """Node 1: Generates the first draft as a raw system instruction."""
    logger.info('Generating Initial Prompt')
    
    # 1. Retrieve the existing history from state
    history = state.get('history', [])
    
    # 2. Convert history list to a single string for the prompt
    history_str = "\n".join(history) if history else "No previous interaction."
    
    # 3. Pass BOTH variables to the chain
    chain = generator_prompt | llm
    response = chain.invoke({
        'requirement': state['requirement'],
        'history': history_str
    })

    # 4. APPEND the new exchange to history so it's remembered next time
    # We add the user's message AND the AI's response
    history.append(f"User: {state['requirement']}")
    history.append(f"AI Generator: {response.content}")
    
    return {
        'generated_prompt': response.content,
        'iteration_count': 0,
        'max_iterations': state.get('max_iterations', settings.MAX_ITERATIONS),
        'history': history # Return the updated list to save it in memory
    }