from app.agent import run_agent
from app.sumarize import summarize

history = []
summary = ""



if __name__ == "__main__":
    while True:
        user_input = input(">> ")

        if user_input.lower() in ["exit", "quit"]:
            break

        # si crece mucho
        if len(history) > 9:
            summary = summarize("\n".join(history), summary)
            history = history[4:8]  # limpias historial
        
        response = run_agent(user_input, history, summary)
        
        history.append(f"User: {user_input}")
        history.append(f"Assistant: {response}")

        print("🤖:", response)