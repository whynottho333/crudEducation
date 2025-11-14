from typing import List, Optional
from abc import ABC, abstractmethod
from .video import Video


class VideoRepository(ABC):
    @abstractmethod
    async def create(self, video: Video) -> Video:
        pass

    @abstractmethod
    async def get_by_id(self, video_id: str) -> Optional[Video]:
        pass

    @abstractmethod
    async def list_all(self) -> List[Video]:
        pass

    @abstractmethod
    async def update(self, video_id: str, video: Video) -> Optional[Video]:
        pass

    @abstractmethod
    async def delete(self, video_id: str) -> bool:
        pass
