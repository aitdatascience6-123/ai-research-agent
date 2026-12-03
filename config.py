
import os
from dotenv import load_dotenv

# Load API keys
load_dotenv()

# API Keys
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# AI Model
GEMINI_MODEL = "gemini-3.5-flash-lite"
