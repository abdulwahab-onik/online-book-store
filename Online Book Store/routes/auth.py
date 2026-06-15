from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy import select

from database import (
    get_db,
    AsyncSession
)

from models import Users

from schemas import (
    UserRegistration,
    UserLogin
)

from dependencies import (
    password_hashing,
    password_verifying,
    create_user_token
)

router = APIRouter(
    prefix="/auth",
    tags=["AUTH"]
)


@router.post("/register")
async def register_user(
    user: UserRegistration,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Users).where(
            Users.email == user.email
        )
    )

    existing_user = (
        result.scalar_one_or_none()
    )

    if existing_user:
        raise HTTPException(
            400,
            "Email already exists"
        )

    new_user = Users(
        username=user.username,
        email=user.email,
        phone=user.phone,
        address=user.address.model_dump(),
        password=password_hashing(
            user.password
        )
    )

    db.add(new_user)

    await db.commit()

    return {
        "message": "Registration successful"
    }


@router.post("/login")
async def login(
    user: UserLogin,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Users).where(
            Users.email == user.email
        )
    )

    existing_user = (
        result.scalar_one_or_none()
    )

    if existing_user is None:
        raise HTTPException(
            400,
            "Invalid credentials"
        )

    if existing_user.status != "active":
        raise HTTPException(
            403,
            "Account inactive"
        )

    if not password_verifying(
        user.password,
        existing_user.password
    ):
        raise HTTPException(
            400,
            "Invalid credentials"
        )

    token = create_user_token(
        existing_user.userid
    )

    return {
        "access_token": token
    }