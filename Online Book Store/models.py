from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    DateTime,
    JSON
)


class Base(DeclarativeBase):
    pass


class Users(Base):
    __tablename__ = "users"

    userid = Column(Integer, primary_key=True, index=True)

    username = Column(String(50), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    phone = Column(String(11), unique=True)

    address = Column(JSON)

    password = Column(String(255), nullable=False)

    role = Column(String(20), default="User")

    status = Column(String(20), default="inactive")


class Books(Base):
    __tablename__ = "books"

    bookid = Column(Integer, primary_key=True)

    bookname = Column(String(100), unique=True)

    description = Column(String(500))

    unit_price = Column(Integer)

    quantity = Column(Integer)

    total_price = Column(Integer)


class Transactions(Base):
    __tablename__ = "transactions"

    transactionid = Column(Integer, primary_key=True)

    userid = Column(
        Integer,
        ForeignKey("users.userid")
    )

    buylist = Column(JSON)

    total_cost = Column(Integer)

    payment_through = Column(String(50))

    paid_status = Column(String(20))

    order_time = Column(DateTime)