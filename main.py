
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
# COLORED KEYBOARD VERSION
# ==========================================

BOT_TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ==========================================
# MAIN COLORED MENU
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
        "🏪 <b>ᴘʀɪᴛᴀᴍ x ʙᴀʙᴜ ꜱᴛᴏʀᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        f"👋 ʜᴇʟʟᴏ, <b>{first_name.upper()}!</b>\n\n"

        "🔑 <b>ᴘʀᴇᴍɪᴜᴍ ᴅɪɢɪᴛᴀʟ ᴋᴇʏꜱ</b>\n\n"

        "🛍️ ᴘʀᴇᴍɪᴜᴍ ᴘʀᴏᴅᴜᴄᴛ ᴄᴏʟʟᴇᴄᴛɪᴏɴ\n"
        "⚡ ꜰᴀꜱᴛ & ꜱᴍᴏᴏᴛʜ ᴅᴇʟɪᴠᴇʀʏ\n"
        "🔐 ꜱᴇᴄᴜʀᴇ ᴏʀᴅᴇʀ ᴇxᴘᴇʀɪᴇɴᴄᴇ\n"
        "🎧 ᴅᴇᴅɪᴄᴀᴛᴇᴅ ᴄᴜꜱᴛᴏᴍᴇʀ ꜱᴜᴘᴘᴏʀᴛ\n\n"

        "━━━━━━━━━━━━━━━━━━\n"
        "✨ <b>ᴘʀᴇᴍɪᴜᴍ • ꜰᴀꜱᴛ • ꜱɪᴍᴘʟᴇ</b>\n\n"

        "👇 ᴄʜᴏᴏꜱᴇ ʏᴏᴜʀ ᴅᴇꜱɪʀᴇᴅ ᴏᴘᴛɪᴏɴ"
    )


# ==========================================
# START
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
# BACK TO MAIN MENU
# REGISTER BEFORE OTHER MENU HANDLERS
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
# CUSTOMER SUPPORT
# ==========================================

@dp.message(F.text == "🆘 Support")
async def support_handler(message: Message):

    support_text = (
        "🆘 <b>ᴄᴜꜱᴛᴏᴍᴇʀ ꜱᴜᴘᴘᴏʀᴛ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "👋 ʜᴇʟʟᴏ! ɴᴇᴇᴅ ʜᴇʟᴘ?\n\n"

        "ɪꜰ ʏᴏᴜ ꜰᴀᴄᴇ ᴀɴʏ ɪꜱꜱᴜᴇ "
        "ᴡɪᴛʜ ᴏᴜʀ ꜱᴛᴏʀᴇ, ᴘʀᴏᴅᴜᴄᴛꜱ "
        "ᴏʀ ᴏʀᴅᴇʀꜱ, ꜰᴇᴇʟ ꜰʀᴇᴇ "
        "ᴛᴏ ᴄᴏɴᴛᴀᴄᴛ ᴏᴜʀ ᴛᴇᴀᴍ.\n\n"

        "💬 <b>ᴅɪʀᴇᴄᴛ ᴄᴏɴᴛᴀᴄᴛ:</b>\n\n"

        '👨‍💻 <a href="https://t.me/BabuGamerXSeller">'
        '@BabuGamerXSeller</a>\n'

        '👨‍💻 <a href="https://t.me/PritamTown">'
        '@PritamTown</a>\n\n'

        "━━━━━━━━━━━━━━━━━━\n"
        "💚 ᴡᴇ ᴀʀᴇ ʜᴀᴘᴘʏ ᴛᴏ ʜᴇʟᴘ!\n\n"

        "ᴛʜᴀɴᴋ ʏᴏᴜ ꜰᴏʀ ᴄʜᴏᴏꜱɪɴɢ "
        "<b>ᴘʀɪᴛᴀᴍ x ʙᴀʙᴜ ꜱᴛᴏʀᴇ</b>."
    )

    await message.answer(
        support_text,
        reply_markup=back_keyboard,
        parse_mode="HTML"
    )


# ==========================================
# OTHER MENU SECTIONS
# ==========================================

responses = {

    "🛒 Shop / Store Product": (
        "🛒 <b>ᴘʀᴏᴅᴜᴄᴛ ꜱᴛᴏʀᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "✨ ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ ᴏᴜʀ ᴅɪɢɪᴛᴀʟ ꜱᴛᴏʀᴇ!\n\n"
        "🛍️ ᴘʀᴇᴍɪᴜᴍ ᴘʀᴏᴅᴜᴄᴛ ᴄᴏʟʟᴇᴄᴛɪᴏɴ\n"
        "⚡ ꜰᴀꜱᴛ ᴅᴇʟɪᴠᴇʀʏ\n\n"
        "ᴘʀᴏᴅᴜᴄᴛ ᴄᴀᴛᴀʟᴏɢ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━"
    ),

    "💰 Add Balance": (
        "💰 <b>ᴀᴅᴅ ʙᴀʟᴀɴᴄᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "👛 ᴍᴀɴᴀɢᴇ ʏᴏᴜʀ ꜱᴛᴏʀᴇ ʙᴀʟᴀɴᴄᴇ.\n\n"
        "💳 ᴛᴏᴘ-ᴜᴘ ᴏᴘᴛɪᴏɴꜱ\n"
        "📋 ᴛʀᴀɴꜱᴀᴄᴛɪᴏɴ ʜɪꜱᴛᴏʀʏ\n\n"
        "ʙᴀʟᴀɴᴄᴇ ꜱʏꜱᴛᴇᴍ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━"
    ),

    "📦 Setup + File": (
        "📦 <b>ꜱᴇᴛᴜᴘ + ꜰɪʟᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "📁 ꜱᴇᴛᴜᴘ ɢᴜɪᴅᴇꜱ\n"
        "📂 ᴘʀᴏᴅᴜᴄᴛ ꜰɪʟᴇꜱ\n"
        "📖 ɪɴꜱᴛᴀʟʟᴀᴛɪᴏɴ ɪɴꜱᴛʀᴜᴄᴛɪᴏɴꜱ\n\n"
        "ᴄᴏɴᴛᴇɴᴛ ᴡɪʟʟ ʙᴇ ᴀᴅᴅᴇᴅ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━"
    ),

    "👤 My Profile + Key History": (
        "👤 <b>ᴍʏ ᴘʀᴏꜰɪʟᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🪪 ʏᴏᴜʀ ᴘᴇʀꜱᴏɴᴀʟ ꜱᴛᴏʀᴇ ᴘʀᴏꜰɪʟᴇ.\n\n"
        "📦 ᴘᴜʀᴄʜᴀꜱᴇ ʜɪꜱᴛᴏʀʏ\n"
        "🔑 ᴋᴇʏ ʜɪꜱᴛᴏʀʏ\n"
        "💰 ᴀᴄᴄᴏᴜɴᴛ ʙᴀʟᴀɴᴄᴇ\n\n"
        "ᴘʀᴏꜰɪʟᴇ ꜱʏꜱᴛᴇᴍ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━"
    ),

    "🎟️ Redeem Code": (
        "🎟️ <b>ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🎁 ʜᴀᴠᴇ ᴀ ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ?\n\n"
        "ʀᴇᴅᴇᴍᴘᴛɪᴏɴ ꜱʏꜱᴛᴇᴍ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "✨ ᴛʜᴀɴᴋ ʏᴏᴜ!"
    )
}


# ==========================================
# MENU HANDLER
# ==========================================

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
