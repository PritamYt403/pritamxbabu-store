
import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton,
)

# ==============================
# PRITAM X STORE - BASIC VERSION
# ==============================

BOT_TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Main Menu Buttons
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="🛒 Product Store"),
            KeyboardButton(text="💰 Add Balance"),
        ],
        [
            KeyboardButton(text="📦 Setup + File"),
            KeyboardButton(text="👤 My Profile"),
        ],
        [
            KeyboardButton(text="🎟️ Redeem Code"),
            KeyboardButton(text="🆘 Support"),
        ],
    ],
    resize_keyboard=True,
    input_field_placeholder="Choose an option..."
)


# Start Command
@dp.message(CommandStart())
async def start_command(message: Message):
    welcome_text = (
        "🟨 <b>WELCOME TO PRITAM X STORE</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🛒 Welcome! Explore our digital store.\n\n"
        "👇 Select an option from the menu below.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "⚡ <b>FAST • SIMPLE • SECURE</b>"
    )

    await message.answer(
        welcome_text,
        reply_markup=main_keyboard,
        parse_mode="HTML"
    )


# Temporary Button Responses
@dp.message(F.text.in_({
    "🛒 Product Store",
    "💰 Add Balance",
    "📦 Setup + File",
    "👤 My Profile",
    "🎟️ Redeem Code",
    "🆘 Support",
}))
async def button_handler(message: Message):
    await message.answer(
        "🟨 <b>Coming Soon!</b>\n\n"
        "This feature will be added in the next update. 🚀",
        parse_mode="HTML"
    )


# Unknown Messages
@dp.message()
async def unknown_message(message: Message):
    await message.answer(
        "👇 Please select an option from the menu.",
        reply_markup=main_keyboard
    )


async def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is missing!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
