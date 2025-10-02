from fastapi import Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.config import settings
from app.db.session import get_session

def pagination_params(
    page: int = Query(1, ge=1),
    size: int = Query(settings.PAGE_SIZE_DEFAULT, ge=1, le=settings.PAGE_SIZE_MAX),
):
    return page, size

def sorting_param(sort: str = Query("created_at_desc")):
    return sort

def q_param(q: str | None = Query(None, min_length=1, max_length=200)):
    return q

async def db_session(session: AsyncSession = Depends(get_session)) -> AsyncSession:
    return session

def ensure_found(obj, obj_name: str = "Item"):
    if obj is None:
        raise HTTPException(status_code=404, detail=f"{obj_name} not found")
    return obj
