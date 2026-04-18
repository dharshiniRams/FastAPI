from fastapi import Header, HTTPException
from jose import jwt
from utils.auth import SECRET_KEY, ALGORITHM

async def get_current_user(token: str = Header(...)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload["user_id"]
    except:
        raise HTTPException(status_code=401, detail="Invalid token")