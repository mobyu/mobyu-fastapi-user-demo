import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from ..models.sms_code import SmsCode
from ..core.config import DEBUG

# 生成6位随机数字
def _random_code() -> str:
    return f"{random.randint(0, 999999):06d}"

def generate_code(db: Session, phone: str) -> str:
    """发送验证码：将旧验证码置为无效，生成新验证码并存入数据库"""
    # 1. 将当前手机号所有未使用且未过期的验证码标记为已使用（失效）
    now = datetime.now()
    db.query(SmsCode).filter(
        SmsCode.phone == phone,
        SmsCode.is_used == False,
        SmsCode.expires_at > now
    ).update({"is_used": True})

    # 2. 生成新验证码
    code = _random_code()
    expires_at = now + timedelta(minutes=3)
    new_code = SmsCode(phone=phone, code=code, expires_at=expires_at)
    db.add(new_code)
    db.commit()

    if DEBUG:
        print(f"[验证码] 手机号 {phone} 验证码: {code}")
    return code

def verify_code(db: Session, phone: str, code: str) -> bool:
    """校验验证码：匹配成功后立即标记为已使用"""
    now = datetime.now()
    record = db.query(SmsCode).filter(
        SmsCode.phone == phone,
        SmsCode.code == code,
        SmsCode.is_used == False,
        SmsCode.expires_at > now
    ).first()

    if not record:
        return False

    # 验证成功，立即失效
    record.is_used = True
    db.commit()
    return True