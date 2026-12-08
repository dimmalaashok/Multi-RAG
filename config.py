import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

GROQ_API_KEY_1 = os.getenv("GROQ_API_KEY_1")
GROQ_API_KEY_2 = os.getenv("GROQ_API_KEY_2")
GROQ_API_KEY_3 = os.getenv("GROQ_API_KEY_3")
GROQ_API_KEY_4 = os.getenv("GROQ_API_KEY_4")
GROQ_API_KEY_5 = os.getenv("GROQ_API_KEY_5")

GEMINI_API_KEY_HR = os.getenv("GEMINI_API_KEY_HR")
GEMINI_API_KEY_FINANCE = os.getenv("GEMINI_API_KEY_FINANCE")
GEMINI_API_KEY_IT = os.getenv("GEMINI_API_KEY_IT")

LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")

RELEVANCE_THRESHOLD = 0.01
