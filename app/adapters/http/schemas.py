from typing import Optional
from pydantic import BaseModel, Field


class VideoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    uploader: Optional[str] = None
    file_url: Optional[str] = None
    thumbnail_url: Optional[str] = None
    duration: Optional[int] = None
