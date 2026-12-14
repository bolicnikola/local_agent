from agent import Agent


def basic_chat():
    agent = Agent("models/Qwen3-4B-Q4_K_M.gguf")
    

    response = agent.simple_generate("Who are you?")
    print(response)

def main():
    try:
        basic_chat()
        print("hello from main")
    except Exception as e:
        print(f"\n Unexpected error: {e}")

if __name__ == "__main__":
    main()