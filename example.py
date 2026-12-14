from agent import Agent


def basic_chat():
    #agent = Agent("models/Qwen3-4B-Q4_K_M.gguf")
    agent = Agent("models/Llama-3.2-3B-Instruct-Q4_K_M.gguf")

    response = agent.simple_generate("Explain what an AI agent is in simple terms")
    print(f"Response: {response}")

def main():
    try:
        basic_chat()
    except Exception as e:
        print(f"\n Unexpected error: {e}")

if __name__ == "__main__":
    main()