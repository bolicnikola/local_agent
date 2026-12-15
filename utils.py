import json


def safe_json_parse(text: str):
    try:
        return json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return None

def extract_json_from_text(text: str):
    if not text:
        return None
    
    text = text.strip()
    if text.startswith('```json'):
        text = text[7:]
    elif text.startswith('```'):
        text = text[3:]
    if text.endswith('```'):
        text = text[:-3]
    text = text.strip()

    prefixes = ["JSON:", "Response:", "Answer:", "Here's the JSON:", "The JSON is:"]
    for prefix in prefixes:
        if text.startswith(prefix):
            text = text[len(prefix):].strip()

    result = safe_json_parse(text)
    if result is not None:
        return result
    
    start = text.find('{')
    end = text.rfind('}')

    if start != -1 and end != -1 and end > start:
        json_text = text[start:end+1]
        result = safe_json_parse(json_text)
        if result is not None:
            return result
        
        if json_text.count('"') % 2 != 0:
            last_quote = json_text.rfind('"')
            if last_quote > 0:
                before = json_text[:last_quote]
                if before.count('"') % 2 == 0:
                    try_fix = json_text[:last_quote+1] + '"' + json_text[last_quote+1] + '}'
                    result = safe_json_parse(try_fix)
                    if result is not None:
                        return result
                    
    start = text.find('[')
    end = text.rfind(']')

    if start != -1 and end != -1 and end > start:
        json_text = text[start:end+1]
        result = safe_json_parse(json_text)

        if result is not None:
            return result
        
    if '{' in text or '[' in text:
        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith('{') or line.startswith('['):
                result = safe_json_parse(line)
                if result is not None:
                    return result
                
    return None

            
        
    