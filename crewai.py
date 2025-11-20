from crewai import Agent, Task, Crew
from helpers.gemini_client import GeminiClient

class MotivationalCrew:
    def __init__(self, gemini_api):
        self.gemini = GeminiClient(gemini_api)

        # AGENT 1
        self.quote_creator = Agent(
            role="Quote Creator",
            goal="Create a motivational quote based on category, tone and length.",
            backstory="Expert quote writer.",
            verbose=True
        )

        # AGENT 2
        self.explainer = Agent(
            role="Quote Explainer",
            goal="Explain the meaning of the given quote.",
            backstory="Loves simple explanations.",
            verbose=True
        )

    def run(self, category, length, tone):
        # ---- TASK 1: Generate Quote ----
        prompt1 = (
            f"Generate a {tone} motivational quote.\n"
            f"Category: {category}\n"
            f"Length: {length}\n"
            f"Quote must be original and inspiring."
        )
        quote = self.gemini.generate(prompt1)

        # ---- TASK 2: Explain ----
        prompt2 = f"Explain this motivational quote in simple words:\n{quote}"
        explanation = self.gemini.generate(prompt2)

        return {
            "original_quote": quote,
            "explanation": explanation,
        }

    def call_agents(self, category, length, tone):
        """Call both agents via the simple run method."""
        return self.run(category, length, tone)

    def call_quote_agent(self, category, length, tone):
        """Calls only the quote-creator agent and returns the quote."""
        prompt = (
            f"Generate a {tone} motivational quote.\n"
            f"Category: {category}\n"
            f"Length: {length}\n"
            f"Quote must be original and inspiring."
        )
        quote = self.gemini.generate(prompt)
        return quote

    def call_explainer_agent(self, quote):
        """Calls only the explainer agent and returns the explanation for a given quote."""
        prompt = f"Explain this motivational quote in simple words:\n{quote}"
        explanation = self.gemini.generate(prompt)
        return explanation

    def crew_workflow(self, category, length, tone):
        """Uses CrewAI Tasks & Crew for orchestration of both agents."""
        # Define tasks
        task1 = Task(
            description=f"Generate a {tone} motivational quote in category {category}, length {length}.",
            expected_output="A single original motivational quote.",
            agent=self.quote_creator,
            markdown=False
        )

        task2 = Task(
            description="Explain the motivational quote in simple words.",
            expected_output="A plain-language explanation of the quote.",
            agent=self.explainer,
            context=[task1],
            markdown=False
        )

        # Assemble crew
        crew = Crew(
            agents=[self.quote_creator, self.explainer],
            tasks=[task1, task2],
            verbose=True
        )

        # Kick off with inputs provided
        inputs = {
            "category": category,
            "length": length,
            "tone": tone
        }
        result = crew.kickoff(inputs=inputs)

        # Extract results
        quote = task1.output.raw
        explanation = task2.output.raw

        return {
            "original_quote": quote,
            "explanation": explanation
        }
