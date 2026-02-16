from .llm_gemini import GeminiLLM

class LLMFactory:

    @staticmethod
    def get_provider(name: str, **kwargs):

        if name == "gemini":
            return GeminiLLM(api_key=kwargs.get("api_key"))

        # Future:
        # elif name == "openai":
        #     return OpenAILLM(api_key=kwargs.get("api_key"))

        raise ValueError(f"Unsupported LLM provider: {name}")
