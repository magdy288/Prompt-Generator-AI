from prompts.refiner import refiner_prompt
from loguru import logger

from graph.state import AgentState
from services.llm_service import llm
import core.logger

def refine_prompt(state: AgentState):
    """Node3: Polishes the prompt based on feedback."""
    logger.info('Refining Prompt')

    chain = refiner_prompt | llm
    
    response = chain.invoke({
        'generated_prompt': state['generated_prompt'],
        'critique': state['critique']
    })

    history = state.get("history", [])
    history.append(f"[REFINER] {response.content}")

    return {
        'generated_prompt': response.content,
        'iteration_count': state['iteration_count'] + 1,
        'history': history
    }