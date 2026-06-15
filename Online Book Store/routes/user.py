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
    Books,
    Transactions
)

from schemas import (
    TransactionDetails
)

from dependencies import (
    isActive
)

router = APIRouter(
    prefix="/user",
    tags=["USER"]
)


@router.get("/books")
async def view_books(
    user=Depends(isActive),
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(Books)
    )

    return result.scalars().all()


@router.post("/buy-books")
async def buy_books(
    transaction: TransactionDetails,
    user=Depends(isActive),
    db: AsyncSession = Depends(get_db)
):
    total_cost = 0

    for item in transaction.buylist:

        result = await db.execute(
            select(Books).where(
                Books.bookid ==
                item.bookid
            )
        )

        book = (
            result.scalar_one_or_none()
        )

        if book is None:
            raise HTTPException(
                404,
                f"Book {item.bookid} not found"
            )

        if book.quantity < item.quantity:
            raise HTTPException(
                400,
                f"{book.bookname} out of stock"
            )

        cost = (
            book.unit_price *
            item.quantity
        )

        total_cost += cost

        book.quantity -= (
            item.quantity
        )

        book.total_price = (
            book.quantity *
            book.unit_price
        )

    new_transaction = Transactions(
        userid=user.userid,
        buylist=[
            item.model_dump()
            for item in transaction.buylist
        ],
        total_cost=total_cost,
        payment_through=
        transaction.payment_through,
        paid_status=
        transaction.paid_status,
        order_time=
        transaction.order_time
    )

    db.add(
        new_transaction
    )

    await db.commit()

    return {
        "message":
        "Purchase successful",
        "total_cost":
        total_cost
    }