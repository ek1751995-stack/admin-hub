"""Точка входа Telegram-бота. Подключим после получения BOT_TOKEN и ID владельца."""

from aiogram import Bot, Dispatcher
from app.config import settings

def create_bot():
    if not settings.bot_token:
        raise RuntimeError("Укажите BOT_TOKEN в .env")
    bot = Bot(token=settings.bot_token)
    dispatcher = Dispatcher()
    return bot, dispatcher
