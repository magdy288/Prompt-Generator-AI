from typing import TypedDict, List

class AgentState(TypedDict):
    """The State of our prompt Generator workflow"""

    # Core user intent
    requirement: str # users original intent

    # Prompt evolution
    generated_prompt: str # the prompt currently being built
    refined_prompt: str

    # Evaluation
    critique: str # Feedback from the evaluator
    critique_score: int # score

    # Iteration control
    iteration_count: int # safety value
    max_iterations: int

    # Memory trace
    history: List[str]