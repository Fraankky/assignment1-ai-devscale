from fastapi import Query

def standard_params(
    limit: int = Query(10, ge=1, le=100, description="Number of items to return"), 
    offset: int = Query(0, ge=0, description="Number of items to skip")
) -> dict:
    return {"limit": limit, "offset": offset}