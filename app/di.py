from app.usecase.video_service import VideoService
from app.adapters.repo.mongo_video_repository import MongoVideoRepository
from app.infrastructure.db import get_database

def get_video_service() -> VideoService:
    db = get_database()
    repo = MongoVideoRepository(db)
    return VideoService(repo)
