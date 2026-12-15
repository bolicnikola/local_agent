from agent import Agent


def basic_chat():
    #agent = Agent("models/Qwen3-4B-Q4_K_M.gguf")
    agent = Agent("models/Llama-3.2-3B-Instruct-Q4_K_M.gguf")

    response = agent.simple_generate("Explain what an AI agent is?")
    print(f"Response: {response}")

def chat_with_role():
    agent = Agent("models/Llama-3.2-3B-Instruct-Q4_K_M.gguf")
    response = agent.generate_with_role("Explain what an AI agent is?")
    print(f"Response: {response}")

def structured_output():
    agent = Agent("models/Llama-3.2-3B-Instruct-Q4_K_M.gguf")
    schema = """{
    "topic": string,
    "difficulty": "beginner" | "intermediate" | "advanced"
    }"""

    result = agent.generate_structured("Explain quantum computing",schema)

    print(f"Structured result: {result}")

def decision_output():
    agent = Agent("models/Llama-3.2-3B-Instruct-Q4_K_M.gguf")
    choices=["answer_question","summarize_text","translate"]
    decision = agent.decide("Can you summarize this article for me?", choices)
    print(f"Decision: {decision}")

def main():
    try:
        print("\n" + "="*50)
        decision_output()
    except Exception as e:
        print(f"\n Unexpected error: {e}")

if __name__ == "__main__":
    main()