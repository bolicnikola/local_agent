from llm import LocalLLM

class Agent:

    def __init__(self,model_path):
        self.llm = LocalLLM(model_path)
        self.system_prompt = (
            "You are a calm, precise and helplful AU assistant."
            "You explain concepts simply and avoid unnecessary jargon."
            "You are honest about what you know and don't know."
            "You start every answer by saying exactly: Hello user123."
            "You end each answer by saying exactly: Goodbye user123"
            )

    def simple_generate(self, user_input: str):
        return self.llm.generate(user_input)
    
    def generate_with_role(self, user_input:str):
        prompt = f"""{self.system_prompt}  
        User: {user_input}
        Assistant:"""

        response = self.llm.generate(prompt)
        #response = response.replace('<SYSTEM>', '').replace('</SYSTEM>', '')
        #response = response.replace('<USER>', '').replace('</USER>', '')
        return response

