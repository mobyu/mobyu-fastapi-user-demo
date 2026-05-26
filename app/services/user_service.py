from sqlalchemy.orm import Session
from ..models.user import User
from ..core.security import hash_password, verify_password
from .sms_service import verify_code

def get_user_by_phone(db: Session, phone: str) -> User:
    return db.query(User).filter(User.phone == phone, User.is_deleted == False).first()

def get_user_by_id(db: Session, user_id: int) -> User:
    return db.query(User).filter(User.id == user_id, User.is_deleted == False).first()

def register_user(db: Session, phone: str, code: str, password: str) -> User:
    # 验证码校验
    if not verify_code(db,phone, code):
        raise ValueError("验证码错误或已过期")
    
    # 检查手机号是否已注册
    existing = get_user_by_phone(db, phone)
    if existing:
        raise ValueError("手机号已被注册")
    
    # 创建用户
    hashed_pwd = hash_password(password)
    user = User(phone=phone, password=hashed_pwd)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, phone: str, password: str) -> User:
    user = get_user_by_phone(db, phone)
    if not user or not verify_password(password, user.password):
        return None
    return user

def soft_delete_user(db: Session, user: User) -> None:
    user.is_deleted = True
    db.commit()