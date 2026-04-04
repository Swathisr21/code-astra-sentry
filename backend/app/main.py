from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import router as analysis_router

app = FastAPI(title="Code Astra Sentry", description="AI-powered Python code analyzer and fixer")

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include analysis routes
app.include_router(analysis_router, prefix="/api")

@app.get("/")
def home():
    return {"message": "Code Astra Sentry API Running 🚀", "docs": "/docs"}