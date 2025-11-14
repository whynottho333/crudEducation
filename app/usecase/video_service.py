from datetime import datetime
from typing import List, Optional
from app.domain.video import Video
from app.domain.repo import VideoRepository

class VideoService:
    def __init__(self, repo: VideoRepository):
        self.repo = repo

    async def create_video(
            self,
            title: str,
            description: str,
            uploader: Optional[int] = None,
            file_url: Optional[str] = None,
            thiumbnail_url: Optional[str] = None,
            duration: Optional[int] = None,
            created_at=datetime.utcnow(),
    ) -> Video:
        video = Video(
            title=title,
            description=description,
            uploader=uploader,
            file_url=file_url,
            thiumbnail_url=thiumbnail_url,
            duration=duration,
            created_at=created_at,
        )
        return await self.repo.create(video)

    async def get_video(self, video_id: str) -> Optional[Video]:
        return await self.repo.get_by_id(video_id)

    async def list_videos(self) -> List[Video]:
        return await self.repo.list_all()

    async def update_video(self, video_id: str, video: Video) -> Optional[Video]:
        return await self.repo.update(video_id, video)

    async def delete_video(self, video_id: str) -> bool:
        return await self.repo.delete(video_id)
