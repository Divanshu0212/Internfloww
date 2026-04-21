from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import match, recommend, skill_gap

app = FastAPI(
    title="InternFlow ML Service",
    description="ML-powered job matching, recommendations, and skill gap analysis",
    version="1.0.0",
    docs_url="/api/ml/docs",
    openapi_url="/api/ml/openapi.json"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(match.router, prefix="/api/ml")
app.include_router(recommend.router, prefix="/api/ml")
app.include_router(skill_gap.router, prefix="/api/ml")


@app.get("/api/ml/health")
async def health_check():
    return {"status": "healthy", "service": "ml-service"}


@app.on_event("startup")
async def startup_event():
    """Load models on startup."""
    from app.models.hybrid import load_model
    load_model()
