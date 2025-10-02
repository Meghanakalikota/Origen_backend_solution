from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.deps import db_session, pagination_params, sorting_param, q_param, ensure_found
from app.repositories.item_repo import ItemRepository
from app.schemas.item import ItemCreate, ItemOut, ItemUpdate, Page, PageMeta

router = APIRouter(prefix="/items", tags=["items"])

@router.post("", response_model=ItemOut, status_code=status.HTTP_201_CREATED)
async def create_item(payload: ItemCreate, session: AsyncSession = Depends(db_session)):
    repo = ItemRepository(session)
    obj = await repo.create(name=payload.name, description=payload.description)
    await session.commit()
    return obj

@router.get("/{item_id}", response_model=ItemOut)
async def get_item(item_id: int, session: AsyncSession = Depends(db_session)):
    repo = ItemRepository(session)
    obj = await repo.get(item_id)
    ensure_found(obj)
    return obj

@router.get("", response_model=Page)
async def list_items(
    session: AsyncSession = Depends(db_session),
    q: str | None = Depends(q_param),
    sort: str = Depends(sorting_param),
    params: tuple[int, int] = Depends(pagination_params),
):
    page, size = params
    repo = ItemRepository(session)
    items, total = await repo.list(q=q, page=page, size=size, sort=sort)
    return Page(meta=PageMeta(page=page, size=size, total=total), data=items)

@router.patch("/{item_id}", response_model=ItemOut)
async def update_item(item_id: int, payload: ItemUpdate, session: AsyncSession = Depends(db_session)):
    repo = ItemRepository(session)
    obj = ensure_found(await repo.get(item_id))
    obj = await repo.update(obj, name=payload.name, description=payload.description)
    await session.commit()
    return obj

@router.delete("/{item_id}", status_code=204)
async def delete_item(item_id: int, session: AsyncSession = Depends(db_session)):
    repo = ItemRepository(session)
    obj = ensure_found(await repo.get(item_id))
    await repo.delete(obj)
    await session.commit()
