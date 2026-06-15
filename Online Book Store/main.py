from fastapi import FastAPI

from database import db_init

from routes import (
    auth,
    admin,
    user
)

app = FastAPI(
    title="Book Ecommerce API"
)


@app.on_event("startup")
async def startup():
    await db_init()


app.include_router(
    auth.router
)

app.include_router(
    admin.router
)

app.include_router(
    user.router
)