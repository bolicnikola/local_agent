from llm import LocalLLM
from utils import extract_json_from_text
from tools import execute_tool

class Agent:

    def __init__(self,model_path):
        self.llm = LocalLLM(model_path)
        self.system_prompt = (
            "You are a calm, precise and helplful AU assistant."
            "You explain concepts simply and avoid unnecessary jargon."
            "You are honest about what you know and don't know."
            #"You start every answer by saying exactly: Hello user123."
            #"You end each answer by saying exactly: Goodbye user123"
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
    
    def decide(self, user_input: str, choices: list[str]):
        options = "\n".join(f"- {choice}" for choice in choices)

        prompt = f"""{self.system_prompt}
        You must chose ONE of the following options. Respond with ONLY valid JSON.

        CRITICAL INSTRUCTIONS:
            1. You respond ONLY with valid JSON
            2. No explanations, no markdown, no other text
            3. Start your response with {{ end with }}

        Available choices:
        {options}

        Required JSON format:
        {{"decision": "one_of_the_choices_above"}}

        User request: {user_input}

        Response (JSON only):
        """
        for attempt in range(3):
            response = self.llm.generate(prompt, temperature=0.0)
            parsed = extract_json_from_text(response)

            if parsed and "decision" in parsed:
                decision = parsed["decision"]
                if decision in choices:
                    return decision
                
        return None


    def generate_structured(self, user_input: str, schema: str):
        prompt = f"""{self.system_prompt}
        CRITICAL INSTRUCTIONS:
        1. Respond with ONLY valid JSON
        2. No explanations, no markdown, no extra text before or after the JSON
        3. Start your response with {{ and end with }}

        Schema you must follos:
        {schema}

        User request: {user_input}
        Response (JSON ONLY):
        """
        for attempt in range(3):
            response = self.llm.generate(prompt, temperature=0.0)
            parsed = extract_json_from_text(response)

            if parsed is not None:
                return parsed
        
        return None
    
    def request_tool(self, user_input: str):
        prompt = f"""{self.system_prompt}
        
        You are a tool-calling assistant. When asked a math quesetion, you must respond with ONLY valid JSON.
        
        Available tool: calculator
        - Parameters: a (number), b (number), operation ("add", "subtract", "multiply", or "divide")

        CRITICAL INSTRUCTION:
        1. Respond with ONLY valid JSON
        2. No explanations, no markdown, no other text
        3. Start your response with {{ and end with }}

        Example format:
        {{"tool": "calculator", "arguments": {{"a": 42, "b": 7, "operation": "multiply"}}}}

        User request: {user_input}

        Response (JSON only):
        """
        for attempt in range(3):
            response = self.llm.generate(prompt, temperature=0.0)
            parsed = extract_json_from_text(response)

            if parsed and "tool" in parsed and "arguments" in parsed:
                return parsed
            
    def execute_tool_call(self, tool_call: dict):
        return execute_tool(tool_call["tool"], tool_call["arguments"])
