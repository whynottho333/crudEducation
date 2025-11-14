from dataclasses import dataclass
from typing import Optional


@dataclass
class Instructor:
    id: Optional[str]
    full_name: str
    email: str
    specialization: str
    experience_years: int
