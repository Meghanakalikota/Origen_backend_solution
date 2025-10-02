from typing import Sequence
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.item import Item

class ItemRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, *, name: str, description: str | None) -> Item:
        obj = Item(name=name, description=description)
        self.session.add(obj)
        await self.session.flush()
        return obj

    async def get(self, item_id: int) -> Item | None:
        return await self.session.get(Item, item_id)

    async def list(self, *, q: str | None, page: int, size: int, sort: str) -> tuple[Sequence[Item], int]:
        stmt = select(Item)
        if q:
            pattern = f"%{q.lower()}%"
            stmt = stmt.where(
                func.lower(Item.name).like(pattern) | func.lower(Item.description).like(pattern)
            )

        total = await self.session.scalar(select(func.count()).select_from(stmt.subquery()))

        order = {
            "name_asc": Item.name.asc(),
            "name_desc": Item.name.desc(),
            "created_at_asc": Item.created_at.asc(),
            "created_at_desc": Item.created_at.desc(),
        }.get(sort, Item.created_at.desc())

        stmt = stmt.order_by(order).offset((page - 1) * size).limit(size)
        result = (await self.session.execute(stmt)).scalars().all()
        return result, int(total or 0)

    async def update(self, item: Item, *, name: str | None, description: str | None) -> Item:
        if name is not None:
            item.name = name
        if description is not None:
            item.description = description
        await self.session.flush()
        return item

    async def delete(self, item: Item) -> None:
        await self.session.delete(item)
