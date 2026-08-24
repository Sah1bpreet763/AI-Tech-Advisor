from fastapi import FastAPI

app = FastAPI(
    title="HR-Tech Advisor API",
    description="AI-Based Digital HR Audit Tool API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "HR-Tech Advisor API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }