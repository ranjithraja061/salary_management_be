from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Salary Management System",
    description="Backend APIs for Salary Management System",
    version="1.0.0"
)

# CORS Configuration
origins = [
    "http://localhost:3000",  # React frontend
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "Salary Management System API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "Server is healthy"
    }