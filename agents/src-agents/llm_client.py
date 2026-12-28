from __future__ import annotations

import time
from google import genai
from google.genai import errors, types

from config import DEFAULT_FALLBACK_MODELS


class GeminiRunner:
    """Wrapper around google-genai with retry, fallback, and token-usage logging."""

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
                    print(f"  -> Calling {model} (attempt {attempt}, input~{len(user_prompt)//4} tok)...")
                    response = self.client.models.generate_content(
                        model=model,
                        contents=user_prompt,
                        config=types.GenerateContentConfig(
                            system_instruction=self.system_prompt,
                            temperature=temperature,
                        ),
                    )
                    usage = getattr(response, "usage_metadata", None)
                    if usage:
                        p_tok = getattr(usage, "prompt_token_count", 0) or 0
                        c_tok = getattr(usage, "candidates_token_count", 0) or 0
                        t_tok = getattr(usage, "total_token_count", p_tok + c_tok) or (p_tok + c_tok)
                        print(f"  [TOKENS] model={model} | in={p_tok} | out={c_tok} | total={t_tok}")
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
