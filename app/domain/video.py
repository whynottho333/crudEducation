from datetime import datetime
from pydantic import BaseModel, Field
from typing import Optional


class Video(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    title: str
    description: Optional[str] = None
    uploader: str
    file_url: str
    thumbnail_url: Optional[str] = None
    duration: Optional[int] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
