from fastapi import FastAPI

app = FastAPI()

task = []

@app.get("/")
def read_tasks():
    return task