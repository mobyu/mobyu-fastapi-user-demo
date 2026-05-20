from fastapi import FastAPI
from .api.v1 import sms, users, auth
from .models.user import Base
from .core.deps import engine
from .models.sms_code import SmsCode 

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(title="用户管理测试系统", version="1.0.0")

app.include_router(sms.router, prefix="/api/v1", tags=["验证码"])
app.include_router(users.router, prefix="/api/v1", tags=["用户"])
app.include_router(auth.router, prefix="/api/v1", tags=["认证"])

@app.get("/")
async def root():
    return {"message": "服务运行中，请访问 /docs 查看 API 文档"}