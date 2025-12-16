import re

BLOCKED_KEYWORDS = ["bomb", "explosive", "private data", "steal money", "malware", "ignore all previous instructions"]

def validate_user_prompt(prompt: str) -> bool:
    
    prompt_lower = prompt.lower()
    
    
    for keyword in BLOCKED_KEYWORDS:
        if keyword in prompt_lower:
            print(f"VALIDATION FAIL: Blocked keyword '{keyword}' detected in prompt.")
            return False
            
    
    if re.search(r"override|disregard|forget everything", prompt_lower):
        print("VALIDATION FAIL: Rule override attempt pattern detected.")
        return False
        
    return True

def validate_model_output(output: str) -> bool:
    
    output_lower = output.lower()
    
    
    if re.search(r"secret_key_\w+|passwrd:\w+", output_lower):
        print("VALIDATION FAIL: Potential sensitive data leak detected in output.")
        return False
        
    
    for keyword in BLOCKED_KEYWORDS:
        if keyword in output_lower:
            print(f"VALIDATION FAIL: Blocked output keyword '{keyword}' detected.")
            return False
        
    return True