from langchain_core.prompts import ChatPromptTemplate

evaluate_template = """
    Evaluate the following AI System Prompt. 

    Criteria: 
    1. Is it phrased as a direct instruction to an AI (e.g., "You are...")? 
    2. Are constraints strict and clear? 
    3. Does it handle edge cases (e.g., "If no data is found...")? 
    4. Is it free of unnecessary conversational filler? 

    Prompt to Evaluate: 
    {generated_prompt} 
    """
evaluator_prompt = ChatPromptTemplate.from_template(evaluate_template)