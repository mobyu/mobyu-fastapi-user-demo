from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...core.deps import get_db, get_current_user
from ...schemas.user import RegisterRequest, UserResponse
from ...services.user_service import register_user, soft_delete_user
from ...models.user import User

router = APIRouter()

@router.post("/users/register", response_model=dict)
async def register(request: RegisterRequest, db: Session = Depends(get_db)):
    try:
        user = register_user(db, request.phone, request.code, request.password)
        return {"message": "注册成功", "user_id": user.id}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.delete("/users/me", response_model=dict)
async def delete_me(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    soft_delete_user(db, current_user)
    return {"message": "用户已注销"}

@router.get("/users/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user