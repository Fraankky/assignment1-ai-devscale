import uuid
from sqlmodel import SQLModel, Field

class Books(SQLModel, table=True):
    id: uuid.UUID | None = Field(default_factory=lambda: uuid.uuid4(), primary_key=True)
    name: str = Field(default="Book Name")
    author: str = Field(default="Author Name")
    description: str | None = Field(default=None)
    
class Members(SQLModel, table=True):
    id: uuid.UUID | None = Field(default_factory=lambda: uuid.uuid4(), primary_key=True)
    name: str = Field(default="Member Name")
    email: str = Field(default="Email Address")
    
    
        