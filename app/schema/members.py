import uuid
from pydantic import BaseModel

class MembersRequest(BaseModel):
    name: str
    email: str
    
    
class MembersResponse(MembersRequest):
    id: uuid.UUID
    name: str
    email: str