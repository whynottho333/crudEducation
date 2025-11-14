from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.domain.video import Video
from app.usecase.video_service import VideoService
from app.adapters.http.schemas import VideoUpdate
from app.adapters.http.auth_router import get_current_user
from app.di import get_video_service

router = APIRouter(prefix="/videos", tags=["Videos"])

@router.post("/", response_model=Video)
async def create_video(
        title: str,
        description: str,
        uploader: str,
        file_url: str,
        thumbnail_url: str,
        duration: int,
        service: VideoService = Depends(get_video_service),
        current_user: dict = Depends(get_current_user)
):
    return await service.create_video(title, description, uploader, file_url, thumbnail_url, duration)

@router.get("/", response_model=List[Video])
async def list_videos(service: VideoService = Depends(get_video_service), current_user: dict = Depends(get_current_user)):
    return await service.list_videos()

@router.get("/{video_id}", response_model=Video)
async def get_video(video_id: str, service: VideoService = Depends(get_video_service), current_user: dict = Depends(get_current_user)):
    video = await service.get_video(video_id)
    if not video:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Video not found")
    return video

@router.put("/{video_id}", response_model=Video)
async def update_video(video_id: str, video: VideoUpdate, service: VideoService = Depends(get_video_service), current_user: dict = Depends(get_current_user)):
    updated = await service.update_video(video_id, video)
    if not updated:
        raise HTTPException(status_code=404, detail="Video not found")
    return updated


@router.delete("/{video_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_video(video_id: str, service: VideoService = Depends(get_video_service), current_user: dict = Depends(get_current_user)):
    success = await service.delete_video(video_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Video not found")
