def calculator(a: float, b: float, operation: str = "add"):
    operations = {
        "add": lambda x, y: x + y,
        "subtract": lambda x, y: x - y,
        "multiply": lambda x, y: x * y,
        "divide": lambda x, y: x / y if y != 0 else float('inf'),
    }

    if operation not in operations:
        raise ValueError(f"Unknown operation: {operation}")
    
    return operations[operation](a,b)

def execute_tool(tool_name: str, arguments: dict):
    tools = {
        "calculator": calculator,
        }
    
    if tool_name not in tools:
        raise ValueError(f"Unknown tool: {tool_name}")
    
    return tools[tool_name](**arguments)