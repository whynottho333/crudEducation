from typing import List, Optional
from abc import ABC, abstractmethod

from .instructor import Instructor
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


class InstructorRepository(ABC):

    @abstractmethod
    async def create(self, instructor: Instructor) -> Instructor:
        pass

    @abstractmethod
    async def get_by_id(self, instructor_id: str) -> Optional[Instructor]:
        pass

    @abstractmethod
    async def list(self) -> List[Instructor]:
        pass

    @abstractmethod
    async def update(self, instructor_id: str, instructor: Instructor) -> Instructor:
        pass

    @abstractmethod
    async def delete(self, instructor_id: str) -> None:
        pass
