from groq import Groq
from app.config.settings import settings


class GroqClient:
    def __init__(self):
        self.client = Groq(api_key=settings.GROQ_API_KEY)
        self.model = settings.GROQ_MODEL

    def generate(self, prompt: str, system: str = None, temperature: float = 0.2) -> str:
        messages = []

        if system:
            messages.append({"role": "system", "content": system})

        messages.append({"role": "user", "content": prompt})

        response = self.client.chat.completions.create(
            model=self.model,  
            messages=messages,
            temperature=temperature,
        )

        return response.choices[0].message.content