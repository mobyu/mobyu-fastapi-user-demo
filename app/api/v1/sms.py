from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ...core.deps import get_db
from ...schemas.user import SendSMSRequest
from ...services.sms_service import generate_code

router = APIRouter()

@router.post("/sms/send")
async def send_sms(request: SendSMSRequest, db: Session = Depends(get_db)):
    code = generate_code(db, request.phone)
    return {"message": "验证码已发送（测试环境请查看日志）"}