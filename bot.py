"""Monetiza tu bot de Telegram — bot.py (aiogram 3 + MGRAM). Run: BOT_TOKEN=... MGRAM_API_KEY=... python bot.py"""
import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message

from mgram_gate import MgramClient, MgramGate

bot = Bot(os.environ["BOT_TOKEN"])
dp = Dispatcher()
mgram = MgramClient(os.environ["MGRAM_API_KEY"])  # clave: @mgram → estadísticas del bot → Settings → API access
gate = MgramGate(mgram)
gate.setup(dp)  # tareas de patrocinadores antes de la respuesta


@dp.message(CommandStart())
async def start(message: Message) -> None:
    await message.answer("¡Hola! Envíame un enlace y me encargo.")


@dp.message(F.text)
async def handle(message: Message) -> None:
    await message.answer(f"Listo: {message.text}")
    await gate.show_ad(message)  # un anuncio tras la respuesta útil


async def main() -> None:
    try:
        await dp.start_polling(bot)
    finally:
        await mgram.close()


if __name__ == "__main__":
    asyncio.run(main())
