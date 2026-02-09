import uuid
from pydantic import BaseModel

class BooksRequest(BaseModel):
    name: str
    author: str
    description: str | None = None
    
class BooksResponse(BooksRequest):
    id: uuid.UUID
    name: str
    author: str
    description: str | None = None  
    
