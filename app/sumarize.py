from app.llm import ask_llm

def summarize(history, previous_summary=""):
    prompt = f"""
        You are a summarizer.

        Previous summary:
        {previous_summary}

        Conversation:
        {history}

        Create a short summary with the most important facts about the user.
        """

    return ask_llm(prompt)