from langchain_core.prompts import ChatPromptTemplate

refine_template = """
    Refine the following AI System Prompt based on the critique. 

    Critical Instruction: Ensure the output remains a direct instruction to an AI (starting with "You are..."). 
    Do not add explanatory text outside the prompt itself. 

    Original Prompt: {generated_prompt} 
    Critique: {critique} 

    Return ONLY the refined system prompt. 
    """
refiner_prompt = ChatPromptTemplate.from_template(refine_template)