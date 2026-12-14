from llama_cpp import Llama

class LocalLLM:
    def __init__(self, model_path:str, temperature:float = 0.2, max_tokens: int = 512, n_ctx: int = 2048):
        self.llm = Llama(model_path = model_path, n_ctx = n_ctx ,verbose = False, seed = -1)
        self.max_tokens = max_tokens
        self.temperature = temperature

    def generate(self, prompt:str, temperature: float = None, stop: list[str] = None):
        kwargs = {
            "prompt": prompt,
            "max_tokens": self.max_tokens,
            "stop": stop if stop is not None else ["</s>", "\n\n", "User:", "Assistant:"]
        }

        kwargs["temperature"] = temperature if temperature is not None else self.temperature

        response = self.llm(**kwargs)
        return response["choices"][0]["text"].strip()
    

    def generate_qwen(self, prompt:str, temperature: float = None, stop: list[str] = None):
        response = self.llm.create_chat_completion(
            messages = [
                {
                    "role": "system",
                    "content": "You are a helpful and concise assistant."
                },
                {
                    "role": "user",
                    "content": prompt + "/no_think"
                }
            ],
            temperature = (temperature if temperature is not None else self.temperature),
            max_tokens = self.max_tokens,
            top_p = 0.8,
            top_k = 20,
            presence_penalty = 1.5
        )

        return response["choices"][0]["message"]["content"].strip()
        