from fastapi import FastAPI

app = FastAPI(
    title="TaskFlow API",
    description="Workflow Automation and Task Management API built with FastAPI",
    version="1.0.0",
)

@app.get("/")
def read_root():
    return {"message": "Welcome to TaskFlow API 🚀"}

