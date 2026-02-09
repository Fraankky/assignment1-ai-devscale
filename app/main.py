from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

from app.core.settings import settings

from app.router.book import book_router
from app.router.member import member_router


app = FastAPI(
    docs_url=None,
    redoc_url=None,
    title= settings.APP_NAME,
    version= settings.VERSION
)


app.include_router(book_router, prefix="/api")
app.include_router(member_router, prefix="/api")

@app.get("/scalar")
def scalar_api_reference():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url, 
        title=app.title
    )