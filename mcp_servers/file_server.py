from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/list")
def list_files(path="."):
    return os.listdir(path)