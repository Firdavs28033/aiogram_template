from aiogram import Router
from .users import router as users_router


def build_router() -> Router:
    router = Router(name="main")
    router.include_router(users_router)
    return router
