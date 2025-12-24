from fastapi import FastAPI, HTTPException
import requests
import os


app = FastAPI()

HF_API_KEY = os.getenv("HF_API_KEY")  # make sure env var is set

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


# ----------------Reusable function (API details hidden)

def generate_summary(text: str) -> dict:
    """
    Generate summary for given text using LLM.

    Returns:
    {
        "summary": str,
        "usage": {
            "input_chars": int,
            "approx_tokens": int
        }
    }
    """

    payload = {"inputs": text}

    response = requests.post(
        HF_URL,
        headers=HEADERS,
        json=payload,
        timeout=15
    )

    # ----- Error handling -----
    if response.status_code == 401:
        raise HTTPException(status_code=401, detail="Unauthorized: Invalid API key")

    if response.status_code == 429:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    if response.status_code != 200:
        raise HTTPException(
            status_code=response.status_code,
            detail=response.text
        )

    result = response.json()
    summary_text = result[0]["summary_text"]

    #------------------- Token usage (approximation)
    input_chars = len(text)
    approx_tokens = input_chars // 4  # ~1 token per 4 chars

    return {
        "summary": summary_text,
        "usage": {
            "input_chars": input_chars,
            "approx_tokens": approx_tokens
        }
    }


# --------------------------API Endpoint

@app.get("/summarize")
def summarize():
    text = """
   Modern humans arrived on the Indian subcontinent from Africa no later than 55,000 years ago.[26][27][28] Their long occupation, predominantly in isolation as hunter-gatherers, has made the region highly diverse.[29] Settled life emerged on the subcontinent in the western margins of the Indus river basin 9,000 years ago, evolving gradually into the Indus Valley Civilisation of the third millennium BCE.[30] By 1200 BCE, an archaic form of Sanskrit, an Indo-European language, had diffused into India from the northwest.[31][32] Its hymns recorded the early dawnings of Hinduism in India.[33] India's pre-existing Dravidian languages were supplanted in the northern regions.[34] By 400 BCE, caste had emerged within Hinduism,[35] and Buddhism and Jainism had arisen, proclaiming social orders unlinked to heredity.[36] Early political consolidations gave rise to the loose-knit Maurya and Gupta Empires.[37] Widespread creativity suffused this era,[38] but the status of women declined,[39] and untouchability became an organised belief.[l][40] In South India, the Middle kingdoms exported Dravidian language scripts and religious cultures to the kingdoms of Southeast Asia.[41]g.
    """

    return generate_summary(text)


