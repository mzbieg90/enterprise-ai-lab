from dotenv import load_dotenv

from config.settings import Settings
from services.llm_service import LLMService

def main():
    load_dotenv()

    settings = Settings.from_environment()

    service = LLMService(settings)

    prompt = "Tell me a joke about software engineers."

    generated_text = service.generate_text(prompt)

    print(generated_text)

if __name__ == "__main__":
    main()