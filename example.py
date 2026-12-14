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

def main():
    try:
        basic_chat()
        print("\n" + "="*20)
        chat_with_role()
    except Exception as e:
        print(f"\n Unexpected error: {e}")

if __name__ == "__main__":
    main()