from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from llm_utils import explain_code_with_llm

app = FastAPI()

class ExplainRequest(BaseModel):
    code: str
    spec: str

@app.post("/ai/explain")
def explain_endpoint(payload: ExplainRequest):
    try:
        return explain_code_with_llm(
            code=payload.code,
            spec=payload.spec
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
