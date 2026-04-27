from fastapi import FastAPI

app = FastAPI()

@app.post("/summarize")
def summarize(payload: dict):
    text = payload.get("text", "")
    return {
        "summary": text[:200],
        "keywords": ["agent", "tool", "mcp"]
    }