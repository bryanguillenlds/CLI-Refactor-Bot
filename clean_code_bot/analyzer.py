"""LLM integration: sends code to Groq API and parses the response."""

import ssl

import httpx
from groq import Groq

from clean_code_bot.prompts import SYSTEM_PROMPT, build_user_prompt

DEFAULT_MODEL = "llama-3.3-70b-versatile"


def _make_http_client() -> httpx.Client:
    """Create an HTTP client with SSL configured for the current system.

    Tries the default httpx SSL first. If that fails (common on macOS with
    asdf/pyenv Python installs), falls back to an explicit SSL context
    loaded from the system's default certificates.
    """
    try:
        client = httpx.Client()
        client.get("https://api.groq.com")
        return client
    except httpx.ConnectError:
        ctx = ssl.create_default_context()
        ctx.load_default_certs()
        return httpx.Client(verify=ctx)


def analyze_and_refactor(
    code: str, file_extension: str, api_key: str, model: str = DEFAULT_MODEL
) -> dict:
    """Send code to Groq for analysis and refactoring.

    Returns a dict with 'analysis' (the CoT reasoning) and
    'refactored_code' (the final clean code).
    """
    http_client = _make_http_client()
    client = Groq(api_key=api_key, http_client=http_client)

    user_message = build_user_prompt(code, file_extension)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        max_tokens=4096,
        temperature=0.2,
    )

    response_text = response.choices[0].message.content
    return _parse_response(response_text)


def _parse_response(response_text: str) -> dict:
    """Extract the analysis and refactored code from the LLM response.

    Expects the response to contain an ANALYSIS section and a ```FINAL_CODE
    fenced block.
    """
    if "```FINAL_CODE" not in response_text:
        raise RuntimeError(
            "The AI response did not contain the expected code block. "
            "This can happen with very large files. Please try again or "
            "use a different model."
        )

    parts = response_text.split("```FINAL_CODE", 1)
    analysis = parts[0].strip()

    code_block = parts[1]
    end_index = code_block.find("```")
    if end_index == -1:
        raise RuntimeError("Malformed AI response: no closing code fence.")

    refactored_code = code_block[:end_index].strip()

    # Strip leading language tag if present (e.g., "python\n...")
    first_line = refactored_code.split("\n", 1)[0].strip()
    if first_line and first_line.isalpha() and len(first_line) < 20:
        refactored_code = refactored_code.split("\n", 1)[1] if "\n" in refactored_code else refactored_code

    return {"analysis": analysis, "refactored_code": refactored_code}
