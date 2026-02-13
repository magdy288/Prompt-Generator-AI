from prompts.evaluator import evaluator_prompt
from loguru import logger
from pydantic import BaseModel, Field

from graph.state import AgentState
from services.llm_service import llm
import core.logger

class Review(BaseModel):
    """Structured review of a prompt."""
    score: int = Field(description='Quality score from 1-10')
    feedback: str = Field(description='Specific feedback on clarity and edge cases')
    needs_improvement: bool = Field(description='True if the prompt need iteration')
    

def evaluate_prompt(state: AgentState):
    """Node 2: Critiques the draft."""
    logger.info(f'Evaluating Prompt Iteration: {state["iteration_count"]}')

    structured_llm = llm.with_structured_output(Review)
    chain = evaluator_prompt | structured_llm
    
    inputs = {'generated_prompt': state['generated_prompt']}
    review: Review = chain.invoke(inputs)

    history = state.get('history', [])
    # Add evaluation logs to history so the refiner knows what happened
    history.append(f'[EVALUATOR] Score={review.score} Feedback={review.feedback}')

    return {
        'critique': review.feedback,
        'critique_score': review.score,
        'history': history
    }