from fastapi import FastAPI

app = FastAPI(
    title="NUZUL Hotel Management System",
    description="Smart Hospitality Management Platform for Iraq",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "project": "NUZUL",
        "message": "Welcome to NUZUL Hotel Management System",
        "version": "1.0.0",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "NUZUL API",
    }
