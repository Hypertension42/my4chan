from pydantic import BaseModel
from typing import Optional

class Post(BaseModel):
    id: Optional[int] = None
    title: str
    content: str
    image_path: str
    thumb_path: str
    