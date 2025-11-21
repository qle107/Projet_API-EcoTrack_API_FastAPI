from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.deps import get_db
from app.crud import crud_user
from app.db.session import get_async_db
from app.schemas.user import UserCreate, UserRead, UserOut
from app.core.security import verify_password, create_access_token

router = APIRouter()

@router.post("/signup", response_model=UserRead, status_code=201)
async def signup(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    u = await crud_user.get_user_by_email(db, payload.email)
    if u:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = await crud_user.create_user(db, payload.email, payload.password)
    return user

@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    user = await crud_user.get_user_by_email(db, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token(str(user.id))
    return {"access_token": token, "token_type": "bearer"}

