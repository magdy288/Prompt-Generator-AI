from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from typing import Literal

from graph.state import AgentState
from graph.nodes.generator import generate_initial_prompt
from graph.nodes.refiner import refine_prompt
from graph.nodes.evaluator import evaluate_prompt

def generate_graph():
    workflow = StateGraph(AgentState)

    # Nodes
    workflow.add_node('generator', generate_initial_prompt)
    workflow.add_node('evaluator', evaluate_prompt)
    workflow.add_node('refiner', refine_prompt)

    # Flow
    workflow.set_entry_point('generator')
    workflow.add_edge('generator', 'evaluator')

    workflow.add_conditional_edges(
        'evaluator',
        _should_continue,

        {
        'refine': 'refiner',
         'end': END
        }
    )
    workflow.add_edge('refiner', 'evaluator')

    memory = MemorySaver()

    return workflow.compile(checkpointer=memory)


def _should_continue(state: AgentState) -> Literal['refine', 'end']:
    if state['iteration_count'] >= state.get('max_iterations', 3):
        return 'end'
    
    if state.get('critique_score', 0) >= 9:
        return 'end'
    
    return 'refine'