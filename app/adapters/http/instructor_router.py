from fastapi import APIRouter, Depends, HTTPException

from app.adapters.http.auth_router import get_current_user
from app.di import get_instructor_service

router = APIRouter(prefix="/instructors", tags=["Instructors"])


@router.post("/")
async def create_instructor(data: dict, service=Depends(get_instructor_service), current_user: dict = Depends(get_current_user)):
    return await service.create(data)


@router.get("/")
async def list_instructors(service=Depends(get_instructor_service), current_user: dict = Depends(get_current_user)):
    return await service.list()


@router.get("/{instructor_id}")
async def get_instructor(instructor_id: str, service=Depends(get_instructor_service), current_user: dict = Depends(get_current_user)):
    result = await service.get(instructor_id)
    if not result:
        raise HTTPException(404, "Not found")
    return result


@router.put("/{instructor_id}")
async def update_instructor(instructor_id: str, data: dict, service=Depends(get_instructor_service), current_user: dict = Depends(get_current_user)):
    updated = await service.update(instructor_id, data)
    if not updated:
        raise HTTPException(404, "Not found")
    return updated


@router.delete("/{instructor_id}")
async def delete_instructor(instructor_id: str, service=Depends(get_instructor_service), current_user: dict = Depends(get_current_user)):
    return await service.delete(instructor_id)
