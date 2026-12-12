
import asyncio
import logging
import os
from html import escape

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton,
)

# ==========================================
# PRITAM X BABU STORE
# PREMIUM COLORED MENU
# ==========================================

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is missing! Add it to GitHub Secrets.")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ==========================================
# BUTTON TEXTS
# ==========================================

SHOP = "🛒 Shop / Store Product"
BALANCE = "💰 Add Balance"
SETUP = "📦 Setup + File"
PROFILE = "👤 My Profile + Key History"
REDEEM = "🎟️ Redeem Code"
SUPPORT = "🆘 Support"
BACK = "⬅️ Back to Main Menu"


# ==========================================
# MAIN COLORED KEYBOARD
# ==========================================

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text=SHOP,
                style="primary"
            )
        ],
        [
            KeyboardButton(
                text=BALANCE,
                style="success"
            ),
            KeyboardButton(
                text=SETUP,
                style="primary"
            )
        ],
        [
            KeyboardButton(
                text=PROFILE,
                style="primary"
            )
        ],
        [
            KeyboardButton(
                text=REDEEM,
                style="primary"
            ),
            KeyboardButton(
                text=SUPPORT,
                style="danger"
            )
        ]
    ],
    resize_keyboard=True,
    is_persistent=True,
    input_field_placeholder="Choose an option..."
)


# ==========================================
# BACK KEYBOARD
# ==========================================

back_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(
                text=BACK,
                style="primary"
            )
        ]
    ],
    resize_keyboard=True,
    is_persistent=True,
    input_field_placeholder="Go back to main menu..."
)


# ==========================================
# WELCOME MESSAGE
# ==========================================

def get_welcome_text(first_name):

    safe_name = escape(first_name)

    return (
        "🏪 <b>ᴘʀɪᴛᴀᴍ x ʙᴀʙᴜ ꜱᴛᴏʀᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        f"👋 ʜᴇʟʟᴏ, <b>{safe_name}!</b>\n\n"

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
# BACK TO MAIN MENU
# ==========================================

@dp.message(F.text == BACK)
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

@dp.message(F.text == SUPPORT)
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
        "@BabuGamerXSeller</a>\n"

        '👨‍💻 <a href="https://t.me/PritamTown">'
        "@PritamTown</a>\n\n"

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

    SHOP: (
        "🛒 <b>ᴘʀᴏᴅᴜᴄᴛ ꜱᴛᴏʀᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "✨ ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ ᴏᴜʀ ᴅɪɢɪᴛᴀʟ ꜱᴛᴏʀᴇ!\n\n"
        "🛍️ ᴘʀᴇᴍɪᴜᴍ ᴘʀᴏᴅᴜᴄᴛ ᴄᴏʟʟᴇᴄᴛɪᴏɴ\n"
        "⚡ ꜰᴀꜱᴛ ᴅᴇʟɪᴠᴇʀʏ\n"
        "🔐 ꜱᴇᴄᴜʀᴇ ᴏʀᴅᴇʀ ᴇxᴘᴇʀɪᴇɴᴄᴇ\n\n"
        "📢 ᴘʀᴏᴅᴜᴄᴛ ᴄᴀᴛᴀʟᴏɢ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━"
    ),

    BALANCE: (
        "💰 <b>ᴀᴅᴅ ʙᴀʟᴀɴᴄᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "👛 ᴍᴀɴᴀɢᴇ ʏᴏᴜʀ ꜱᴛᴏʀᴇ ʙᴀʟᴀɴᴄᴇ.\n\n"
        "💳 ʙᴀʟᴀɴᴄᴇ ᴛᴏᴘ-ᴜᴘ\n"
        "📋 ᴛʀᴀɴꜱᴀᴄᴛɪᴏɴ ʜɪꜱᴛᴏʀʏ\n\n"
        "📢 ʙᴀʟᴀɴᴄᴇ ꜱʏꜱᴛᴇᴍ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━"
    ),

    SETUP: (
        "📦 <b>ꜱᴇᴛᴜᴘ + ꜰɪʟᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "📁 ꜱᴇᴛᴜᴘ ɢᴜɪᴅᴇꜱ\n"
        "📂 ᴘʀᴏᴅᴜᴄᴛ ꜰɪʟᴇꜱ\n"
        "📖 ɪɴꜱᴛᴀʟʟᴀᴛɪᴏɴ ɪɴꜱᴛʀᴜᴄᴛɪᴏɴꜱ\n\n"
        "📢 ᴄᴏɴᴛᴇɴᴛ ᴡɪʟʟ ʙᴇ ᴀᴅᴅᴇᴅ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━"
    ),

    PROFILE: (
        "👤 <b>ᴍʏ ᴘʀᴏꜰɪʟᴇ + ᴋᴇʏ ʜɪꜱᴛᴏʀʏ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🪪 ʏᴏᴜʀ ᴘᴇʀꜱᴏɴᴀʟ ꜱᴛᴏʀᴇ ᴘʀᴏꜰɪʟᴇ.\n\n"
        "📦 ᴘᴜʀᴄʜᴀꜱᴇ ʜɪꜱᴛᴏʀʏ\n"
        "🔑 ᴋᴇʏ ʜɪꜱᴛᴏʀʏ\n"
        "💰 ᴀᴄᴄᴏᴜɴᴛ ʙᴀʟᴀɴᴄᴇ\n\n"
        "📢 ᴘʀᴏꜰɪʟᴇ ꜱʏꜱᴛᴇᴍ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━"
    ),

    REDEEM: (
        "🎟️ <b>ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🎁 ʜᴀᴠᴇ ᴀ ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ?\n\n"
        "ᴄᴏᴅᴇ ʀᴇᴅᴇᴍᴘᴛɪᴏɴ ꜱʏꜱᴛᴇᴍ "
        "ᴡɪʟʟ ʙᴇ ᴀᴅᴅᴇᴅ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "✨ ᴛʜᴀɴᴋ ʏᴏᴜ!"
    )
}


# ==========================================
# MENU HANDLER
# ==========================================

@dp.message(F.text.in_(list(responses.keys())))
async def menu_handler(message: Message):

    section_text = responses.get(message.text)

    if section_text is None:
        return

    await message.answer(
        section_text,
        reply_markup=back_keyboard,
        parse_mode="HTML"
    )


# ==========================================
# MAIN
# ==========================================

async def main():

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
