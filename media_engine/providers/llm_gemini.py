from google import genai
from .base_llm import BaseLLM

class GeminiLLM(BaseLLM):

    def __init__(self, api_key: str):
        self.client = genai.Client(api_key=api_key)

    def generate_text(self, prompt: str) -> str:

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text









# import google.generativeai as genai
# from .base_llm import BaseLLM

# class GeminiLLM(BaseLLM):

#     def __init__(self, api_key: str):
#         genai.configure(api_key=api_key)
#         self.model = genai.GenerativeModel("gemini-pro")

#     def generate_text(self, prompt: str) -> str:
#         response = self.model.generate_content(prompt)
#         return response.text
