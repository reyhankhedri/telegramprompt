"""
Translation & AI Integration Module.

Translate a Persian prompt into fluent English.
Providers, in order:
  1. Gemini  (needs GEMINI_API_KEY)
  2. OpenAI  (needs OPENAI_API_KEY)
  3. MyMemory free endpoint (no key)
  4. Google Translate free endpoint (no key)
"""

import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

INSTRUCTION = (
    "Translate the following text into clear, natural English. "
    "If it is already English, return it unchanged. "
    "Keep the structure and line breaks. Return only the translation.\n\n"
    "Text:\n{text}"
)


def validate_prompt(prompt: str) -> bool:
    """Check if prompt is valid."""
    return bool(prompt and prompt.strip())


def clean_prompt(prompt: str) -> str:
    """Remove extra spaces but keep line breaks."""
    lines = [" ".join(line.split()) for line in prompt.splitlines()]
    return "\n".join(line for line in lines if line)


# ----------------------------
# Providers
# ----------------------------

def _gemini(prompt: str):
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return None

    from google import genai

    client = genai.Client(api_key=api_key)
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    response = client.models.generate_content(
        model=model,
        contents=INSTRUCTION.format(text=prompt),
    )
    text = (response.text or "").strip()
    if not text:
        raise RuntimeError("Gemini returned an empty answer.")
    return text


def _openai(prompt: str):
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        return None

    from openai import OpenAI

    client = OpenAI(
        api_key=api_key,
        base_url=os.getenv("OPENAI_BASE_URL", "").strip() or None,
    )
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": INSTRUCTION.format(text="")},
            {"role": "user", "content": prompt},
        ],
    )
    text = (response.choices[0].message.content or "").strip()
    if not text:
        raise RuntimeError("OpenAI returned an empty answer.")
    return text


def _mymemory(prompt: str):
    from deep_translator import MyMemoryTranslator

    result = MyMemoryTranslator(source="fa-IR", target="en-US").translate(prompt)
    if not result:
        raise RuntimeError("MyMemory returned an empty answer.")
    return result.strip()


def _google_free(prompt: str):
    from deep_translator import GoogleTranslator

    result = GoogleTranslator(source="auto", target="en").translate(prompt)
    if not result:
        raise RuntimeError("Google Translate returned an empty answer.")
    return result.strip()


PROVIDERS = [
    ("Gemini", _gemini),
    ("OpenAI", _openai),
    ("MyMemory (free)", _mymemory),
    ("Google Translate (free)", _google_free),
]


# ----------------------------
# Main Functions
# ----------------------------

def translate_prompt(prompt: str) -> str:
    """Translate with the first provider that works."""
    errors = []

    for name, provider in PROVIDERS:
        try:
            result = provider(prompt)
            if result:
                return result
        except Exception as exc:
            errors.append(f"{name}: {exc}")

    raise RuntimeError("Translation failed. " + " | ".join(errors))


def process_prompt(prompt: str) -> str:
    if not validate_prompt(prompt):
        raise ValueError("Prompt is empty.")

    return translate_prompt(clean_prompt(prompt))


if __name__ == "__main__":
    print(process_prompt(input("Prompt: ")))
