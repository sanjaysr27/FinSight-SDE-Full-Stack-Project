from fastapi import FastAPI

app = FastAPI(
    title = "FinSight API",
    description = "Backend API for the FinSight portfolio analytics platform",
    version = "0.1.0"
)

@app.get("/")

def root():
    return{
        "message" : "Welcome to FinSight API!"
    }

@app.get("/health")

def health_check():
    return{
        "status" : "healthy"
    }