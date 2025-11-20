import os
import google.generativeai as genai

class GeminiClient:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is missing in .env")

        genai.configure(api_key=self.api_key)

        self.model = genai.GenerativeModel("gemini-1.5-flash")

    def generate_quote(self, prompt):
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"ERROR: {e}"
