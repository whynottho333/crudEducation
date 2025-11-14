from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from app.domain.video import Video
from app.domain.repo import VideoRepository

class MongoVideoRepository(VideoRepository):
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.get_collection("videos")

    async def create(self, video: Video) -> Video:
        video_dict = video.dict(by_alias=True, exclude={"id"})
        result = await self.collection.insert_one(video_dict)
        video_dict["_id"] = str(result.inserted_id)
        return Video(**video_dict)

    async def get_by_id(self, video_id: str) -> Optional[Video]:
        doc = await self.collection.find_one({"_id": ObjectId(video_id)})
        if not doc:
            return None
        doc["_id"] = str(doc["_id"])
        return Video(**doc)

    async def list_all(self) -> List[Video]:
        videos = []
        async for doc in self.collection.find():
            doc["_id"] = str(doc["_id"])   # ✅ Convert ObjectId to string
            videos.append(Video(**doc))
        return videos

    async def update(self, video_id: str, video: Video) -> Optional[Video]:
        updated_data = {k: v for k, v in video.dict(exclude_unset=True).items() if k != "id"}
        result = await self.collection.update_one({"_id": ObjectId(video_id)}, {"$set": updated_data})
        if result.modified_count:
            return await self.get_by_id(video_id)
        return None

    async def delete(self, video_id: str) -> bool:
        result = await self.collection.delete_one({"_id": ObjectId(video_id)})
        return result.deleted_count > 0
