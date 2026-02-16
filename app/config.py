import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    MODEL_NAME = "gemini-2.5-flash"
    OUTPUT_DIR = "outputs"
    BACKGROUND_VIDEO = "assets/background.mp4"
    BACKGROUND_MUSIC = "assets/music.mp3"

settings = Settings()