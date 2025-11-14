from app.domain.instructor import Instructor
from app.domain.repo import InstructorRepository


class InstructorService:

    def __init__(self, repo: InstructorRepository):
        self.repo = repo

    async def create(self, data: dict) -> Instructor:
        instructor = Instructor(
            id=None,
            full_name=data["full_name"],
            email=data["email"],
            specialization=data["specialization"],
            experience_years=data["experience_years"],
        )
        return await self.repo.create(instructor)

    async def list(self):
        return await self.repo.list()

    async def get(self, instructor_id: str):
        return await self.repo.get(instructor_id)

    async def update(self, instructor_id: str, data: dict):
        current = await self.repo.get(instructor_id)
        if not current:
            return None

        updated = Instructor(
            id=instructor_id,
            full_name=data.get("full_name", current.full_name),
            email=data.get("email", current.email),
            specialization=data.get("specialization", current.specialization),
            experience_years=data.get("experience_years", current.experience_years),
        )
        return await self.repo.update(instructor_id, updated)

    async def delete(self, instructor_id: str):
        return await self.repo.delete(instructor_id)
