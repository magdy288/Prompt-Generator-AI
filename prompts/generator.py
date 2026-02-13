from langchain_core.prompts import ChatPromptTemplate

generate_template = """
    You are a Meta-Prompting Expert. 

    Your goal is to write a **System Instruction** for an AI model based on the user's requirement. 

    --- PREVIOUS CONVERSATION HISTORY ---
    {history}
    --- END HISTORY ---

    Rules: 
    1. Do NOT use markdown headers like '## Context' or '## Goal'. 
    2. Write a cohesive block of instructions using 'You are...', 'Your task is...', 'You must...'. 
    3. Include delimiters (like triple quotes) for input data sections if needed. 
    4. The output must be raw text ready to be pasted into an LLM system message. 

    User Requirement: {requirement} 
    """
generator_prompt = ChatPromptTemplate.from_template(generate_template)