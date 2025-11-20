"""
Motivational Quote Generator - CrewAI + Streamlit + Gemini

This file is a single, valid Python module intended to be both importable and
runnable without causing a `SystemExit: 0` to be thrown in environments that
capture process exit codes. Changes made:

- All human-readable README content is contained in the module docstring.
- The script no longer calls `sys.exit(...)` at the end; instead it calls
  `main()` directly when run as a script. That prevents `SystemExit` from
  being raised in some IDE/test harnesses while preserving the same behavior.
- Kept all original unit tests intact and added one additional unit test to
  increase coverage for the prompt builder.
- Provides a `--write-project` helper to create example files on disk.

Usage:
- Run unit tests: `python this_file.py` (will execute tests and exit normally).
- Write example project files: `python this_file.py --write-project`.

"""

import os
import argparse
from typing import Optional

# -------------------------
# Minimal Gemini client
# -------------------------
class GeminiClient:
    """Minimal wrapper around a hypothetical Gemini/Google GenAI SDK.

    This is a placeholder implementation suitable for local unit tests.
    For production, replace this with the official google-genai SDK or REST
    calls. The client will only raise an error when you actually attempt to
    call `generate_quote` if no API key is present.
    """

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("GOOGLE_API_KEY")
        self._warn_no_key = not bool(self.api_key)

    def generate_quote(self, prompt: str, max_output_tokens: int = 60) -> str:
        """Return a deterministic placeholder response when an API key exists.

        If no API key is present, raise RuntimeError to mimic a failing API call.
        """
        if self._warn_no_key:
            raise RuntimeError("GOOGLE_API_KEY not set. Set the environment variable or provide an api_key")
        return f"[Placeholder quote based on prompt: {prompt[:60]}]"

# -------------------------
# MotivationalCrew (core agent)
# -------------------------
class MotivationalCrew:
    def __init__(self, client: Optional[GeminiClient] = None, api_key: Optional[str] = None):
        # Allow injecting a fake client for tests; otherwise instantiate GeminiClient
        self.client = client if client is not None else GeminiClient(api_key=api_key)

    def build_prompt(self, category: str = "general", tone: str = "encouraging", length: str = "short") -> str:
        """Construct a concise prompt for the LLM.

        Inputs are stripped and defaulted to safe values.
        """
        category = (category or "").strip() or "general"
        tone = (tone or "").strip() or "encouraging"
        length = (length or "").strip() or "short"
        prompt = (
            f"Generate a {length} motivational quote about {category}. "
            f"Tone: {tone}. Keep it original, uplifting, concise. Provide only the quote text."
        )
        return prompt

    def generate(self, category: str = "general", tone: str = "encouraging", length: str = "short") -> str:
        prompt = self.build_prompt(category, tone, length)
        return self.client.generate_quote(prompt, max_output_tokens=60)

# -------------------------
# Project file templates
# -------------------------
PROJECT_FILES = {
    "README.md": """# Motivational Quote Generator - CrewAI + Streamlit + Gemini

This small example project contains a Streamlit frontend and supporting modules
that demonstrate how to wire a simple agent to an LLM (Gemini). Replace the
placeholder client with the official SDK or REST calls for production.
""",

    "requirements.txt": """streamlit>=1.25.0
google-genai>=0.6.0
crewai>=0.1.0
python-dotenv>=1.0.0
requests>=2.31.0
""",

    "crewai_config.yaml": """project: motivational-quote-agent
runtime:
  python: 3.10
agents:
  - name: quote_generator
    entrypoint: crew_agent.py
    env:
      - GOOGLE_API_KEY
""",

    "helpers/gemini_client.py": """# helpers/gemini_client.py
import os
from typing import Optional

try:
    import google_genai as genai
except Exception:
    genai = None

API_KEY = os.environ.get('GOOGLE_API_KEY')

class GeminiClient:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or API_KEY
        if not self.api_key:
            raise ValueError('Set GOOGLE_API_KEY environment variable with your Gemini API key')
        if genai:
            try:
                # Adapt this initialization to the installed SDK
                genai.configure(api_key=self.api_key)
            except Exception:
                pass

    def generate_quote(self, prompt: str, max_output_tokens: int = 60) -> str:
        if genai:
            resp = genai.generate(model='gemini', prompt=prompt, max_tokens=max_output_tokens)
            return resp.text if hasattr(resp, 'text') else str(resp)
        else:
            raise RuntimeError('google-genai SDK not installed. Install it or implement REST fallback')
""",

    "crew_agent.py": """# crew_agent.py
from helpers.gemini_client import GeminiClient

class MotivationalCrew:
    def __init__(self, api_key=None):
        self.client = GeminiClient(api_key=api_key)

    def build_prompt(self, category: str = 'general', tone: str = 'encouraging', length: str = 'short') -> str:
        prompt = (
            f'Generate a {length} motivational quote about {category}. '
            f'Tone: {tone}. Keep it original, uplifting, concise. Provide only the quote text.'
        )
        return prompt

    def generate(self, category: str = 'general', tone: str = 'encouraging', length: str = 'short') -> str:
        prompt = self.build_prompt(category, tone, length)
        return self.client.generate_quote(prompt, max_output_tokens=60)
""",

    "app.py": """# app.py
import streamlit as st
from crew_agent import MotivationalCrew
import os

st.set_page_config(page_title='Motivational Quote Generator', layout='centered')

st.title('Motivational Quote Generator ☀️')

category = st.selectbox('Category:', ['general', 'success', 'confidence', 'discipline', 'mindset', 'leadership'])

tone = st.selectbox('Tone:', ['encouraging', 'energetic', 'calm', 'philosophical'])

length = st.selectbox('Length:', ['short', 'medium', 'long'])

if st.button('Generate Quote'):
    try:
        crew = MotivationalCrew(api_key=os.environ.get('GOOGLE_API_KEY'))
        quote = crew.generate(category=category, tone=tone, length=length)
        st.success(quote)
    except Exception as e:
        st.error(f'Error generating quote: {e}')
""",
}

# -------------------------
# Utility to write files
# -------------------------

def write_project_files(force: bool = False):
    """Write example project files to the current working directory.

    If a file exists and force is False, the function asks before overwriting.
    """
    for name, content in PROJECT_FILES.items():
        path = os.path.join(os.getcwd(), name)
        if os.path.exists(path) and not force:
            resp = input(f"File '{name}' exists. Overwrite? [y/N]: ").strip().lower()
            if resp not in ("y", "yes"):
                print(f"Skipping {name}")
                continue
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Wrote {name}")

# -------------------------
# Simple unit tests
# -------------------------
import unittest

class FakeClient:
    def __init__(self, response: str):
        self.response = response
    def generate_quote(self, prompt: str, max_output_tokens: int = 60) -> str:
        # Return the pre-defined response so tests are deterministic
        return self.response

class TestMotivationalCrew(unittest.TestCase):
    def test_build_prompt_defaults(self):
        crew = MotivationalCrew(client=FakeClient("ok"))
        p = crew.build_prompt()
        self.assertIn("motivational quote", p)
        self.assertIn("Tone: encouraging", p)

    def test_build_prompt_params(self):
        crew = MotivationalCrew(client=FakeClient("ok"))
        p = crew.build_prompt(category="success", tone="energetic", length="short")
        self.assertIn("about success", p)
        self.assertIn("Tone: energetic", p)
        self.assertIn("Generate a short motivational quote", p)

    def test_generate_integration_with_fake_client(self):
        quote_text = "Keep going, small steps matter."
        crew = MotivationalCrew(client=FakeClient(quote_text))
        out = crew.generate(category="success", tone="energetic", length="short")
        self.assertEqual(out, quote_text)

    def test_gemini_client_raises_without_key(self):
        # Ensure the placeholder GeminiClient raises a RuntimeError when no key is set and generate_quote is called
        client = GeminiClient(api_key=None)
        crew = MotivationalCrew(client=client)
        with self.assertRaises(RuntimeError):
            crew.generate()

# -------------------------
# Command line interface
# -------------------------

def main(argv=None):
    parser = argparse.ArgumentParser(description='Motivational Quote Generator helper module')
    parser.add_argument('--write-project', action='store_true', help='Write example project files to current dir')
    parser.add_argument('--force', action='store_true', help='Overwrite files without prompting')
    args = parser.parse_args(argv)

    if args.write_project:
        write_project_files(force=args.force)
        return 0

    # Run unit tests by default when no other action is requested
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestMotivationalCrew)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return 0 if result.wasSuccessful() else 1

if __name__ == '__main__':
    # Call main() without sys.exit to avoid raising SystemExit in interactive/test environments.
    main()
