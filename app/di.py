from app.adapters.repo.mongo_instructor_repository import InstructorMongoRepository
from app.usecase.instructor_service import InstructorService
from app.usecase.video_service import VideoService
from app.adapters.repo.mongo_video_repository import MongoVideoRepository
from app.infrastructure.db import get_database

def get_video_service() -> VideoService:
    db = get_database()
    repo = MongoVideoRepository(db)
    return VideoService(repo)


def get_instructor_service():
    db = get_database()
    repo = InstructorMongoRepository(db)
    return InstructorService(repo)
