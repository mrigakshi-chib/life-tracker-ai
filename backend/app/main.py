from fastapi import FastAPI

app = FastAPI(
    title="Life Tracker AI API",
    description="Backend API for an all-in-one life, learning, job search, and wellness tracker.",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"message": "Life Tracker AI backend is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}