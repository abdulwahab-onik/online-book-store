from fastapi import (
    Depends,
    HTTPException
)

from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from jose import (
    jwt,
    JWTError
)

from pwdlib import PasswordHash

from sqlalchemy import select

from database import (
    get_db,
    AsyncSession
)

from models import Users

from datetime import (
    datetime,
    timedelta,
)

security = HTTPBearer()

password_manager = (
    PasswordHash.recommended()
)

SECRET_KEY = "your-secret-key"


def password_hashing(
    plain_password: str
):
    return password_manager.hash(
        plain_password
    )


def password_verifying(
    plain_password: str,
    hashed_password: str
):
    return password_manager.verify(
        plain_password,
        hashed_password
    )


def create_user_token(
    userid: int
):
    payload = {
        "sub": str(userid),
        "exp": datetime.utcnow()
        + timedelta(hours=1)
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm="HS256"
    )


def decode_token(token: str):
    try:
        return jwt.decode(
            token,
            SECRET_KEY,
            algorithms=["HS256"]
        )
    except JWTError:
        return None


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    payload = decode_token(
        credentials.credentials
    )

    if payload is None:
        raise HTTPException(
            401,
            "Invalid token"
        )

    userid = int(
        payload["sub"]
    )

    result = await db.execute(
        select(Users).where(
            Users.userid == userid
        )
    )

    user = result.scalar_one_or_none()

    if user is None:
        raise HTTPException(
            401,
            "Invalid token"
        )

    return user


async def isAdmin(
    user=Depends(get_current_user)
):
    if user.role != "Admin":
        raise HTTPException(
            403,
            "Admin only"
        )

    return user


async def isActive(
    user=Depends(get_current_user)
):
    if user.status != "active":
        raise HTTPException(
            403,
            "User inactive"
        )

    return user