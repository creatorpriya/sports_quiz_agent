import os
from dotenv import load_dotenv

load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Chroma Database Path
CHROMA_DB_PATH = "./chroma_db"

# Collection Name
COLLECTION_NAME = "sports_collection"

SUPPORTED_SPORTS = [
    "Cricket",
    "Football",
    "Basketball",
    "Badminton",
    "Tennis"
]

DIFFICULTY_LEVELS = [
    "Easy",
    "Medium",
    "Hard"
]

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Please add it inside the .env file."
    )