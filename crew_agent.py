import google.generativeai as genai

# Configure your Gemini API key
genai.configure(api_key="AIzaSyCYW3MfmP2MWVhr7WCtuf_b8Za4p7oiiqs")

class MotivationalCrew:
    def __init__(self):
        # Load the model ONCE
        self.model = genai.GenerativeModel("models/gemini-2.5-flash")

    # -------------------- QUOTE GENERATION --------------------
    def generate(self, category, tone, length):
        prompt = (
            f"Write a motivational quote.\n"
            f"Category: {category}\n"
            f"Tone: {tone}\n"
            f"Length: {length}\n"
            f"Make it original and inspiring."
        )

        response = self.model.generate_content(prompt)
        return response.text

    # -------------------- QUOTE EXPLANATION --------------------
    def explain(self, quote):
        if not quote:
            return "No quote available to explain."

        prompt = (
            f"Explain the meaning of this motivational quote in simple words:\n\n"
            f"Quote: {quote}"
        )

        response = self.model.generate_content(prompt)
        return response.text
