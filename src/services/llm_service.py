from urllib import response

from google import genai

from config.settings import Settings

class LLMService:

    def __init__(self, settings: Settings):
        self._model = settings.llm.model
        self._client = genai.Client(
            api_key=settings.llm.api_key
        )
        
    def generate_text(self, prompt: str) -> str:
        response = self._client.models.generate_content(
        model=self._model,
        contents=prompt
    )
        return response.text