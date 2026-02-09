from app.models.database import Members
from app.models.engine import get_db
from app.schema.members import MembersResponse, MembersRequest


from sqlmodel import select
from fastapi import APIRouter, Depends, HTTPException, status

member_router = APIRouter(
    prefix="/members",
    tags=["Members"]
)

@member_router.get("/", status_code=status.HTTP_200_OK, response_model=list[MembersResponse])
def get_members(db =Depends(get_db)):
    
    stmt = select(Members)
    results = db.exec(stmt)
    members = results.all()
    
    return members

@member_router.post("/", status_code=status.HTTP_201_CREATED, response_model=MembersRequest)
def create_member(body: MembersRequest, db =Depends(get_db)):
    try:
        new_member= Members(name=body.name, email=body.email)
        db.add(new_member)
        db.commit()
        db.refresh(new_member)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    
    return new_member
