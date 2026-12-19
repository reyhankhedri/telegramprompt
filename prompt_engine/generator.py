from .templates import PROMPT_TEMPLATES

def generate_prompt(user_text, prompt_type):
    template = PROMPT_TEMPLATES[prompt_type]
    prompt = f"""
نقش:
{template['role']}
هدف:
{user_text}
الزامات:
"""
    for item in template["requirements"]:
        prompt += f"- {item}\n"
    return prompt