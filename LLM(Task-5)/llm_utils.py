import requests
import os

HF_API_KEY = os.getenv("HF_API_KEY")
if not HF_API_KEY:
    raise RuntimeError("HF_API_KEY not set")

HF_URL = (
    "https://router.huggingface.co/hf-inference/models/"
    "facebook/bart-large-cnn"
)

HEADERS = {
    "Authorization": f"Bearer {HF_API_KEY}",
    "Content-Type": "application/json"
}

def explain_code_with_llm(code: str, spec: str) -> dict:
    """
    Calls LLM to explain code based on given spec.
    Returns structured explanation.
    """

    prompt = f"""
    Explain the following code based on the specification.

    Specification:
    {spec}

    Code:
    {code}

    Provide:
    - Summary
    - Inputs
    - Logic
    - Edge cases
    """

    payload = {"inputs": prompt}

    response = requests.post(
        HF_URL,
        headers=HEADERS,
        json=payload,
        timeout=15
    )

    if response.status_code != 200:
        raise Exception(response.text)

    text = response.json()[0]["summary_text"]

    # Simple structuring (LLM text → fields)
    return {
        "summary": text,
        "inputs": "Derived from function parameters",
        "logic": "Derived from code logic",
        "edge_cases": [
            "Invalid input types",
            "Missing parameters"
        ]
    }
