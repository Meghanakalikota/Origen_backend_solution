from pydantic import BaseModel, Field

class ItemBase(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=2000)

class ItemCreate(ItemBase):
    pass

class ItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=2000)

class ItemOut(ItemBase):
    id: int
    class Config:
        from_attributes = True

class PageMeta(BaseModel):
    page: int
    size: int
    total: int

class Page(BaseModel):
    meta: PageMeta
    data: list[ItemOut]
