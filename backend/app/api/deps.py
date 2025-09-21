from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import JWTError
from app.core.security import decode_token
from app.core.config import settings
from app.db.session import SessionLocal
from app.models.user import UserRole
from app.schemas.auth import TokenData

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_token(token: str = Depends(oauth2_scheme)) -> TokenData:
    try:
        payload = decode_token(token)
        return TokenData(sub=payload["sub"], role=payload["role"], store_id=payload["store_id"])
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

def require_role(*allowed: UserRole):
    def wrapper(td: TokenData = Depends(get_current_token)) -> TokenData:
        if allowed and td.role not in allowed:
            raise HTTPException(status_code=403, detail="Insufficient permissions")
        return td
    return wrapper