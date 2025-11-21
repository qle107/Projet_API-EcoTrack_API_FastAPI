from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.api.deps import get_db, require_admin
from app.crud import crud_user
from app.db.session import get_async_db
from app.schemas.user import UserRead, UserUpdate, UserCreate, UserOut

router = APIRouter()

@router.get("/", response_model=List[UserRead])
async def list_users(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db), admin=Depends(require_admin)):
    return await crud_user.list_users(db, skip, limit)

@router.get("/{user_id}", response_model=UserRead)
async def read_user(user_id: int, db: AsyncSession = Depends(get_db), admin=Depends(require_admin)):
    u = await crud_user.get_user(db, user_id)
    if not u:
        raise HTTPException(status_code=404, detail="User not found")
    return u

@router.patch("/{user_id}", response_model=UserRead)
async def patch_user(user_id: int, payload: UserUpdate, db: AsyncSession = Depends(get_db),
                     admin=Depends(require_admin)):
    u = await crud_user.update_user(db, user_id, is_active=payload.is_active, role=payload.role)
    if not u:
        raise HTTPException(status_code=404, detail="User not found")
    return u

@router.delete("/{user_id}")
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db), admin=Depends(require_admin)):
    await crud_user.delete_user(db, user_id)
    return {"ok": True}

@router.post("/create-admin", response_model=UserOut)
async def create_admin(payload: UserCreate, db: AsyncSession = Depends(get_async_db)):
    # ensure role is admin
    payload.role = "admin"

    # check if email already exists
    existing_user = await crud_user.get_user_by_email(db, payload.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Admin with this email already exists")

    user = await crud_user.create_user(db, payload.email, payload.password, payload.role)
    return user