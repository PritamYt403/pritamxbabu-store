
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

# ==========================================
# PRITAM X BABU STORE
# COLORED REPLY KEYBOARD
# ==========================================

BOT_TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ==========================================
# MAIN COLORED KEYBOARD
# ==========================================

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="🛒 Shop / Store Product",
                style="primary"
            )
        ],
        [
            KeyboardButton(
                text="💰 Add Balance",
                style="success"
            ),
            KeyboardButton(
                text="📦 Setup + File",
                style="primary"
            )
        ],
        [
            KeyboardButton(
                text="👤 My Profile + Key History",
                style="primary"
            )
        ],
        [
            KeyboardButton(
                text="🎟️ Redeem Code",
                style="primary"
            ),
            KeyboardButton(
                text="🆘 Support",
                style="danger"
            )
        ]
    ],
    resize_keyboard=True,
    is_persistent=True,
    input_field_placeholder="Choose an option..."
)


# ==========================================
# BACK BUTTON
# ==========================================

back_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text="⬅️ Back to Main Menu",
                style="danger"
            )
        ]
    ],
    resize_keyboard=True,
    is_persistent=True
)


# ==========================================
# WELCOME MESSAGE
# ==========================================

def get_welcome_text(first_name):

    return (
        "🏪 <b>PRITAM X BABU STORE</b> 🏪\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"👋 <b>HELLO, {first_name.upper()}!</b>\n\n"
        "🔑 <b>PREMIUM DIGITAL KEYS</b>\n\n"
        "🏪 WIDE PRODUCT CATALOG\n"
        "⚡ SIMPLE STORE EXPERIENCE\n"
        "🔐 SECURE ACCOUNT\n"
        "🆘 CUSTOMER SUPPORT\n\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "<b>TAP ANY BUTTON BELOW TO BEGIN.</b>"
    )


# ==========================================
# START COMMAND
# ==========================================

@dp.message(CommandStart())
async def start_command(message: Message):

    first_name = message.from_user.first_name or "User"

    await message.answer(
        get_welcome_text(first_name),
        reply_markup=main_keyboard,
        parse_mode="HTML"
    )


# ==========================================
# CUSTOMER SUPPORT
# ==========================================

@dp.message(F.text == "🆘 Support")
async def support_handler(message: Message):

    support_text = (
        "🆘 <b>CUSTOMER SUPPORT</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "👋 <b>HELLO! NEED HELP?</b>\n\n"
        "If you face any problems with our store, "
        "products, payments or orders, feel free "
        "to contact our support team.\n\n"
        "💬 <b>DM US ANYTIME:</b>\n\n"
        "👨‍💻 https://t.me/BabuGamerXSeller\n"
        "👨‍💻 https://t.me/PritamTown\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💚 We are always happy to help you!\n\n"
        "🙏 Thank you for choosing "
        "<b>PRITAM X BABU STORE</b>."
    )

    await message.answer(
        support_text,
        reply_markup=back_keyboard,
        parse_mode="HTML"
    )


# ==========================================
# BACK TO MAIN MENU
# ==========================================

@dp.message(F.text == "⬅️ Back to Main Menu")
async def back_to_home(message: Message):

    first_name = message.from_user.first_name or "User"

    await message.answer(
        get_welcome_text(first_name),
        reply_markup=main_keyboard,
        parse_mode="HTML"
    )


# ==========================================
# OTHER MENU BUTTONS
# ==========================================

responses = {

    "🛒 Shop / Store Product": (
        "🔵 <b>PRODUCT STORE</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🛒 Welcome to our Product Store!\n\n"
        "Our product catalog will be available soon.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💙 THANK YOU!"
    ),

    "💰 Add Balance": (
        "🟡 <b>ADD BALANCE</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "💰 Manage your store balance here.\n\n"
        "Balance options will be available soon.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💛 THANK YOU!"
    ),

    "📦 Setup + File": (
        "🟢 <b>SETUP + FILE</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "📦 Setup guides and files will be "
        "available here soon.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💚 STAY UPDATED!"
    ),

    "👤 My Profile + Key History": (
        "🔵 <b>MY PROFILE + KEY HISTORY</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "👤 Your personal profile.\n\n"
        "📦 Purchase history\n"
        "🔑 Key history\n"
        "💰 Account balance\n\n"
        "Profile system will be available soon."
    ),

    "🎟️ Redeem Code": (
        "🔴 <b>REDEEM CODE</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🎟️ Redeem your available code here.\n\n"
        "Redeem system will be available soon.\n\n"
        "❤️ THANK YOU!"
    )
}


@dp.message(F.text.in_(responses.keys()))
async def menu_handler(message: Message):

    text = responses.get(message.text)

    await message.answer(
        text,
        reply_markup=back_keyboard,
        parse_mode="HTML"
    )


# ==========================================
# MAIN
# ==========================================

async def main():

    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is missing!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
