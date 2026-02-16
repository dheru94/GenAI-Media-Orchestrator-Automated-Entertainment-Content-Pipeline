import os
from dotenv import load_dotenv
from media_engine.providers.llm_factory import LLMFactory

load_dotenv()


class ScriptService:

    def __init__(self, provider: str = "gemini"):
        api_key = os.getenv("GEMINI_API_KEY")
        self.llm = LLMFactory.get_provider(provider, api_key=api_key)

    def generate_script(
        self,
        topic: str,
        content_type: str = "daily_horoscope",
        language: str = "hi",
        tone: str = "emotional and engaging",
        duration_seconds: int = 60,
    ) -> str:
        """
        Generate a structured script for short-form entertainment content.

        Args:
            topic: Core idea, e.g. "Aries today" or "Weekly love horoscope".
            content_type: High-level template, e.g. "daily_horoscope",
                          "weekly_horoscope", "show_intro", "recap".
            language: ISO language code, e.g. "hi" for Hindi, "en" for English.
            tone: Desired tone, e.g. "emotional and engaging", "funny", "dramatic".
            duration_seconds: Target approximate duration of the narration.
        """

        prompt = f"""
You are a creative writer for a digital entertainment platform.

Write a {duration_seconds}-second {content_type.replace('_', ' ')} script in language code "{language}".

Topic: {topic}

Constraints:
- Tone: {tone}
- Target duration: around {duration_seconds} seconds when spoken naturally.
- Structure the script with a clear beginning, middle, and end.
- Avoid repetition and keep it concise and engaging for short-form audio/video.
- Do NOT include any instructions to the voice artist or editor, only the final script text.
"""

        return self.llm.generate_text(prompt)
