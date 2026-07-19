import json
import google.generativeai as genai

from src.config import GEMINI_API_KEY
from src.database import SportsVectorDB
from src.search import SportsSearch


class QuizGenerator:

    def __init__(self):

        # Configure Gemini
        genai.configure(api_key=GEMINI_API_KEY)

        # Use latest supported model
        self.model = genai.GenerativeModel(
            model_name="models/gemini-flash-latest"
        )

        # Load local database
        self.db = SportsVectorDB()
        self.db.load_data("data/sports_facts.json")

        # Search engine
        self.search = SportsSearch()

    ##########################################################

    def generate(self, sport, difficulty):

        # Local facts
        local_facts = self.db.search(sport)

        # Latest news
        web_results = self.search.search(
            f"Latest {sport} news",
            max_results=3
        )

        context = "\n".join(local_facts)

        if web_results:
            context += "\n\nLatest Information:\n"
            context += "\n".join(web_results)

        prompt = f"""
You are an expert sports quiz generator.

Generate EXACTLY FIVE multiple choice questions.

Sport:
{sport}

Difficulty:
{difficulty}

Context:
{context}

Rules:

1. Use ONLY the provided context.
2. Do NOT invent facts.
3. Every question must be unique.
4. Each question must have exactly four options:
   A, B, C and D.
5. Mention the correct answer.
6. Give a one-line explanation.
7. Return ONLY valid JSON.
8. Do NOT wrap the response inside markdown.

Example:

[
  {{
    "question":"Who won ...?",
    "options": {{
      "A":"...",
      "B":"...",
      "C":"...",
      "D":"..."
    }},
    "answer":"A",
    "explanation":"..."
  }}
]
"""

        try:

            response = self.model.generate_content(prompt)

            text = response.text.strip()

            # Remove markdown if Gemini returns it
            if text.startswith("```json"):
                text = text.replace("```json", "")

            if text.startswith("```"):
                text = text.replace("```", "")

            text = text.replace("```", "").strip()

            return json.loads(text)

        except json.JSONDecodeError:
            print("\nGemini returned invalid JSON:\n")
            print(text)
            return []

        except Exception as e:
            print("\nGemini Error:\n")
            print(e)
            return []