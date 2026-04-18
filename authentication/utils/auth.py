from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
import hashlib

# 🔐 CONFIG
SECRET_KEY = "supersecretkey"   # ⚠️ move to .env in production
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

# 🔑 Password hashing config
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# 🔐 HASH PASSWORD (SAFE FOR LONG PASSWORDS)
def hash_password(password: str) -> str:
    # Convert to fixed length using SHA256
    hashed = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return pwd_context.hash(hashed)


# 🔍 VERIFY PASSWORD
def verify_password(plain_password: str, hashed_password: str) -> bool:
    # Apply SAME transformation
    hashed = hashlib.sha256(plain_password.encode("utf-8")).hexdigest()
    return pwd_context.verify(hashed, hashed_password)


# 🎟 CREATE ACCESS TOKEN
def create_access_token(data: dict) -> str:
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# 🔓 DECODE TOKEN (VERY IMPORTANT - you were missing this)
def decode_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None