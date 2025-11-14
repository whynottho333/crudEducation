from bson import ObjectId
from typing import List

from motor.motor_asyncio import AsyncIOMotorDatabase

from app.domain.instructor import Instructor
from app.domain.repo import InstructorRepository


class InstructorMongoRepository(InstructorRepository):

    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["instructors"]

    async def create(self, instructor: Instructor) -> Instructor:
        payload = instructor.__dict__.copy()
        payload.pop("id")
        result = await self.collection.insert_one(payload)
        instructor.id = str(result.inserted_id)
        return instructor

    async def get_by_id(self, instructor_id: str):
        doc = await self.collection.find_one({"_id": ObjectId(instructor_id)})
        if not doc:
            return None
        return Instructor(
            id=str(doc["_id"]),
            full_name=doc["full_name"],
            email=doc["email"],
            specialization=doc["specialization"],
            experience_years=doc["experience_years"]
        )

    async def list(self) -> List[Instructor]:
        docs = await self.collection.find().to_list(1000)
        return [
            Instructor(
                id=str(d["_id"]),
                full_name=d["full_name"],
                email=d["email"],
                specialization=d["specialization"],
                experience_years=d["experience_years"]
            ) for d in docs
        ]

    async def update(self, instructor_id: str, instructor: Instructor):
        await self.collection.update_one(
            {"_id": ObjectId(instructor_id)},
            {"$set": instructor.__dict__}
        )
        return instructor

    async def delete(self, instructor_id: str):
        await self.collection.delete_one({"_id": ObjectId(instructor_id)})
