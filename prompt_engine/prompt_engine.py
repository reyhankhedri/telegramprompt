from .classifier import classify_request
from .generator import generate_prompt
from .enhancer import enhance_prompt

def create_prompt(user_text):
    if not user_text or not user_text.strip():
        return "خطا: لطفاً یک متن معتبر وارد کنید."
    
    prompt_type = classify_request(user_text)
    prompt = generate_prompt(user_text, prompt_type)
    final_prompt = enhance_prompt(prompt, prompt_type)
    
    return final_prompt