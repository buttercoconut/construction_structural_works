# main.py
from fastapi import FastAPI
from database.engine import engine, Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Construction Structural Works API", version="1.0.0")

# Include routers
from api.structures import router as structures_router
app.include_router(structures_router)

# Health check
@app.get("/health")
def health():
    return {"status": "ok"}
