from ..core.security import create_access_token

def generate_token(user_id: int) -> str:
    return create_access_token(data={"sub": user_id})