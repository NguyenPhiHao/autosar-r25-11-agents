from __future__ import annotations

import time
from google import genai
from google.genai import errors, types

from config import DEFAULT_FALLBACK_MODELS


class GeminiRunner:
    """Wrapper around google-genai with automatic retry and model fallback."""

    def __init__(self, api_key: str, primary_model: str, system_prompt: str) -> None:
        self.client = genai.Client(api_key=api_key)
        self.primary_model = primary_model
        self.system_prompt = system_prompt

    def generate(self, user_prompt: str, temperature: float = 0.1) -> str:
        models_to_try = [self.primary_model] + [
            m for m in DEFAULT_FALLBACK_MODELS if m != self.primary_model
        ]
        last_err: Exception | None = None

        for model in models_to_try:
            for attempt in range(1, 3):
                try:
                    print(f"  -> Calling {model} (attempt {attempt})...")
                    response = self.client.models.generate_content(
                        model=model,
                        contents=user_prompt,
                        config=types.GenerateContentConfig(
                            system_instruction=self.system_prompt,
                            temperature=temperature,
                        ),
                    )
                    return response.text or ""
                except errors.APIError as exc:
                    last_err = exc
                    code = getattr(exc, "code", None)
                    if code in (429, 500, 503, 504):
                        wait_s = 4 * attempt
                        print(f"  [WARN] {model} HTTP {code}. Waiting {wait_s}s...")
                        time.sleep(wait_s)
                        continue
                    if code == 404:
                        print(f"  [SKIP] {model} not available (HTTP 404).")
                        break
                    raise

        raise RuntimeError(f"All Gemini models failed. Last error: {last_err}")
