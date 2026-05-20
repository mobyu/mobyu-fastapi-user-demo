from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ...core.deps import get_db
from ...schemas.user import LoginRequest
from ...services.user_service import authenticate_user
from ...services.auth_service import generate_token

router = APIRouter()

@router.post("/auth/login")
async def login(request: LoginRequest, db: Session = Depends(get_db)):
    user = authenticate_user(db, request.phone, request.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="手机号或密码错误"
        )
    token = generate_token(user.id)
    return {"access_token": token, "token_type": "bearer"}