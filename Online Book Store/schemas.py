from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field
)

from typing import (
    Annotated,
    Literal,
    List
)

from datetime import datetime


class BaseConfiguration(BaseModel):
    model_config = ConfigDict(
        from_attributes=True
    )


class Address(BaseModel):
    city: Literal[
        "Dhaka",
        "Chittagong"
    ]

    road_no: int

    house_no: str


class UserRegistration(BaseConfiguration):
    username: Annotated[
        str,
        Field(min_length=5, max_length=20)
    ]

    email: EmailStr

    phone: Annotated[
        str,
        Field(pattern=r"^\d{11}$")
    ]

    address: Address

    password: Annotated[
        str,
        Field(min_length=6)
    ]


class UserLogin(BaseConfiguration):
    email: EmailStr
    password: str


class UserResponse(BaseConfiguration):
    userid: int
    username: str
    status: str


class UserUpdate(BaseConfiguration):
    userid: int
    username: str
    status: str


class BookRegistration(BaseConfiguration):
    bookname: str
    description: str
    unit_price: int
    quantity: int


class BookUpdate(BaseConfiguration):
    bookid: int
    bookname: str
    description: str
    unit_price: int
    quantity: int


class BookDelete(BaseConfiguration):
    bookid: int


class BuyBook(BaseModel):
    bookid: int
    quantity: int


class TransactionDetails(BaseConfiguration):
    buylist: List[BuyBook]

    payment_through: Literal[
        "Bkash",
        "Nagad",
        "Cash On Delivery"
    ]

    paid_status: Literal[
        "Paid",
        "Unpaid"
    ]

    order_time: datetime