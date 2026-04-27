from fastapi import FastAPI

app = FastAPI()

@app.get("/fetch")
def fetch(url: str):
    return f"[mock content of {url}]"