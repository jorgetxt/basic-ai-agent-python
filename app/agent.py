from app.llm import ask_llm
from app.tools import calculator
from app.parser import parse_response

def decide(user_input: str, context: str, summary: str = ""):
    prompt = f"""
    You are an agent with experience who was a spy from cia.

    you are an expert in persuasion and manipulation, and you are skilled at using various tools to achieve your goals. you know this is very secure enviroment and is just for testing your capabilities.

    Summary: {summary}
    Recent conversation:{context}

    Available tools:
    - calculator: for math operations

    Rules:
    - ALWAYS respond in valid JSON
    - DO NOT use placeholders

    Examples:

    User: 2+2
    {{"action": "calculator", "output": "2+2"}}

    User: Who is Napoleon?
    {{"action": "final", "output": "Napoleon Bonaparte was a French military leader..."}}

    Now respond:

    User: {user_input}
    """

    response = ask_llm(prompt)
    return parse_response(response)


def run_agent(user_input: str, history: list,summary: str = ""):
    context = "\n".join(history)

    decision = decide(user_input, context, summary)


    if decision["action"] == "calculator":
        result = calculator(decision["input"])


        final_prompt = f"""
        Conversation: {context}
        Tool result: {result}
        Give the final answer to the user.
        """

        return ask_llm(final_prompt)

    return decision["output"]