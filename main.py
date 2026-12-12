
import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

# ==================================
# PRITAM X BABU STORE
# BASIC INLINE KEYBOARD VERSION
# ==================================

BOT_TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ==================================
# INLINE MENU BUTTONS
# ==================================

main_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🛒 Shop / Store Product",
                callback_data="menu_shop"
            )
        ],
        [
            InlineKeyboardButton(
                text="💰 Add Balance",
                callback_data="menu_balance"
            ),
            InlineKeyboardButton(
                text="📦 Setup + File",
                callback_data="menu_setup"
            )
        ],
        [
            InlineKeyboardButton(
                text="👤 My Profile + Key History",
                callback_data="menu_profile"
            )
        ],
        [
            InlineKeyboardButton(
                text="🎟️ Redeem Code",
                callback_data="menu_redeem"
            ),
            InlineKeyboardButton(
                text="🆘 Support",
                callback_data="menu_support"
            )
        ]
    ]
)


# ==================================
# START COMMAND
# ==================================

@dp.message(CommandStart())
async def start_command(message: Message):

    first_name = message.from_user.first_name or "User"

    welcome_text = (
        "🏪 <b>PRITAM X BABU STORE</b> 🏪\n\n"
        f"👋 <b>HELLO, {first_name.upper()}!</b>\n\n"
        "🔑 <b>PREMIUM DIGITAL PRODUCTS</b>\n"
        "⚡ Fast and simple store experience.\n\n"
        "🛒 Browse our product catalog\n"
        "📦 Setup and file information\n"
        "👤 Profile and order history\n"
        "🎟️ Redeem your code\n"
        "🆘 Contact support\n\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "<b>TAP ANY BUTTON BELOW TO BEGIN.</b>"
    )

    await message.answer(
        welcome_text,
        reply_markup=main_keyboard,
        parse_mode="HTML"
    )


# ==================================
# BUTTON CALLBACK HANDLER
# ==================================

@dp.callback_query(F.data.startswith("menu_"))
async def menu_handler(callback: CallbackQuery):

    responses = {
        "menu_shop": "🛒 Product Store\n\nComing Soon! 🚀",
        "menu_balance": "💰 Add Balance\n\nComing Soon! 🚀",
        "menu_setup": "📦 Setup + File\n\nComing Soon! 🚀",
        "menu_profile": "👤 My Profile + Key History\n\nComing Soon! 🚀",
        "menu_redeem": "🎟️ Redeem Code\n\nComing Soon! 🚀",
        "menu_support": "🆘 Support\n\nComing Soon! 🚀",
    }

    text = responses.get(
        callback.data,
        "This feature is coming soon! 🚀"
    )

    await callback.answer()

    await callback.message.answer(text)


# ==================================
# MAIN
# ==================================

async def main():

    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is missing!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
