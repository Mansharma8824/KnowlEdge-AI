from fastapi import FastAPI
from app.api.v1.health import router as health_router

app = FastAPI(
    title= "KnowlEdge AI",
    description=(
        "Enterprise Knowledge Intelligence "
        "and Agentic Document Copilot"        
    ),
    version= "0.1.0"
)

app.include_router(
    health_router,
    prefix= "/api/v1"
)

@app.get("/")
async def root():
    return {
        "message": "Welcome to KnowlEdge AI"
    }