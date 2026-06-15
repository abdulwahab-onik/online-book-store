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

from models import (
    Users,
    Books
)

from schemas import (
    UserUpdate,
    UserResponse,
    BookRegistration,
    BookUpdate,
    BookDelete
)

from dependencies import (
    isAdmin
)

router = APIRouter(
    prefix="/admin",
    tags=["ADMIN"]
)


@router.post(
    "/update-user",
    response_model=UserResponse
)
async def update_user(
    user: UserUpdate,
    admin=Depends(isAdmin),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Users).where(
            Users.userid == user.userid
        )
    )

    existing_user = (
        result.scalar_one_or_none()
    )

    if existing_user is None:
        raise HTTPException(
            404,
            "User not found"
        )

    existing_user.username = (
        user.username
    )

    existing_user.status = (
        user.status
    )

    await db.commit()

    await db.refresh(
        existing_user
    )

    return existing_user


@router.post("/book-register")
async def register_book(
    book: BookRegistration,
    admin=Depends(isAdmin),
    db: AsyncSession = Depends(get_db)
):
    new_book = Books(
        bookname=book.bookname,
        description=book.description,
        unit_price=book.unit_price,
        quantity=book.quantity,
        total_price=
        book.unit_price *
        book.quantity
    )

    db.add(new_book)

    await db.commit()

    return new_book


@router.put("/book-update")
async def update_book(
    book: BookUpdate,
    admin=Depends(isAdmin),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Books).where(
            Books.bookid == book.bookid
        )
    )

    existing_book = (
        result.scalar_one_or_none()
    )

    if existing_book is None:
        raise HTTPException(
            404,
            "Book not found"
        )

    existing_book.bookname = (
        book.bookname
    )

    existing_book.description = (
        book.description
    )

    existing_book.unit_price = (
        book.unit_price
    )

    existing_book.quantity = (
        book.quantity
    )

    existing_book.total_price = (
        book.unit_price *
        book.quantity
    )

    await db.commit()

    return existing_book


@router.delete(
    "/book-delete/{bookid}"
)
async def delete_book(
    bookid: int,
    admin=Depends(isAdmin),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Books).where(
            Books.bookid == bookid
        )
    )

    book = result.scalar_one_or_none()

    if book is None:
        raise HTTPException(
            404,
            "Book not found"
        )

    await db.delete(book)

    await db.commit()

    return {
        "message":
        "Book deleted"
    }