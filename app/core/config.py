import os
from dotenv import load_dotenv

load_dotenv()

# 直接读取完整的数据库连接 URL，不再拼接
DATABASE_URL = os.getenv("DATABASE_URL")

SECRET_KEY = os.getenv("SECRET_KEY", "default-secret-key")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))
DEBUG = os.getenv("DEBUG", "True").lower() == "true"