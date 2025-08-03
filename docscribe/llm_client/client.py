import os
from openai import OpenAI, APIConnectionError, AuthenticationError
from dotenv import load_dotenv

load_dotenv(override=True)


class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):

        if self._initialized:
            return

        self.groq_model = "llama3-70b-8192"
        self.gemini_model = "gemini-2.5-flash"
        self.openai_model = "gpt-4o-mini-2024-07-18"

        self.groq_client = self._create_client(
            "GROQ_API_KEY", "https://api.groq.com/openai/v1"
        )
        self.gemini_client = self._create_client(
            "GEMINI_API_KEY", "https://generativelanguage.googleapis.com/v1beta/openai/"
        )
        self.openai_client = self._create_client(
            "OPENAI_API_KEY", "https://api.openai.com/v1"
        )

    def _create_client(self, env_key, base_url):
        api_key = os.getenv(env_key, None)
        if api_key:
            return OpenAI(api_key=api_key, base_url=base_url)
        return None

    def validate_client(self, client, name):
        if not client:
            # print(f"[{name}] Client not configured.")
            return False
        try:
            # Simulating ping
            client.models.list()
            # print(f"[{name}] API key is valid.")
            return True

        except (APIConnectionError, AuthenticationError) as e:
            print(f"[{name}] API key invalid or connection failed: {e}")
            return False

        except Exception as e:
            print(f"[{name}] Unexpected error: {e}")
            return False

    def validate_all(self):
        print( {
            "Groq": self.validate_client(self.groq_client, "Groq"),
            "Gemini": self.validate_client(self.gemini_client, "Gemini"),
            "OpenAI": self.validate_client(self.openai_client, "OpenAI"),
        })

if __name__ == "__main__":
    s1 = Settings()
    s2 = Settings()
    print(s1 is s2)
