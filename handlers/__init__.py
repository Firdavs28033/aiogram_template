from aiogram import Router
from .users import build_users_router


def build_router() -> Router:
    router = Router(name="main")
    router.include_router(build_users_router())
    return router
