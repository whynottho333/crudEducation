from fastapi import FastAPI, HTTPException, Depends
from app.adapters.http.video_router import router as video_router
from app.adapters.http.auth_router import router as auth_router
from app.adapters.http.instructor_router import router as instructor_router
from app.infrastructure.db import get_database
app = FastAPI(title="Skillora")

app.include_router(video_router)
app.include_router(auth_router)
app.include_router(instructor_router)

@app.get("/health")
async def health(name: str):
    return {"status": "ok"}


@app.get("/health/db", tags=["Health"])
async def health_db(db=Depends(get_database)):
    try:
        await db.client.admin.command("ping")
        return {"status": "ok", "database": db.name}
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Database connection failed: {str(e)}")

