
import asyncio
import logging
import os
from html import escape

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

# ==========================================
# PRITAM X BABU STORE
# PREMIUM INLINE MENU
# ==========================================

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is missing!")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ==========================================
# BUTTON STYLES
# primary = BLUE
# success = GREEN
# danger  = RED
# ==========================================

def btn(text, callback_data, style="primary"):
    return InlineKeyboardButton(
        text=text,
        callback_data=callback_data,
        style=style
    )


# ==========================================
# MAIN MENU KEYBOARD
# ==========================================

def get_main_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[

            [
                btn(
                    "🛒 Shop / Store Product",
                    "menu_shop",
                    "primary"
                )
            ],

            [
                btn(
                    "💰 Add Balance",
                    "menu_balance",
                    "success"
                ),
                btn(
                    "📦 Setup + File",
                    "menu_setup",
                    "primary"
                )
            ],

            [
                btn(
                    "👤 My Profile + Key History",
                    "menu_profile",
                    "primary"
                )
            ],

            [
                btn(
                    "🎟️ Redeem Code",
                    "menu_redeem",
                    "primary"
                ),
                btn(
                    "🆘 Support",
                    "menu_support",
                    "danger"
                )
            ]

        ]
    )


# ==========================================
# BACK BUTTON
# ==========================================

def get_back_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                btn(
                    "⬅️ Back to Main Menu",
                    "menu_home",
                    "primary"
                )
            ]
        ]
    )


# ==========================================
# SUPPORT KEYBOARD
# ==========================================

def get_support_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[

            [
                InlineKeyboardButton(
                    text="👨‍💻 Contact Support 1",
                    url="https://t.me/BabuGamerXSeller",
                    style="success"
                )
            ],

            [
                InlineKeyboardButton(
                    text="👨‍💻 Contact Support 2",
                    url="https://t.me/PritamTown",
                    style="success"
                )
            ],

            [
                btn(
                    "⬅️ Back to Main Menu",
                    "menu_home",
                    "primary"
                )
            ]

        ]
    )


# ==========================================
# WELCOME MESSAGE
# ==========================================

def get_welcome_text(first_name):

    name = escape(first_name)

    return (
        "🏪 <b>ᴘʀɪᴛᴀᴍ x ʙᴀʙᴜ ꜱᴛᴏʀᴇ</b> 🏪\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        f"👋 <b>ʜᴇʟʟᴏ, {name.upper()}!</b>\n\n"

        "🔑 <b>ᴘʀᴇᴍɪᴜᴍ ᴅɪɢɪᴛᴀʟ ᴋᴇʏꜱ</b>\n\n"

        "🛍️ ᴡɪᴅᴇ ᴘʀᴏᴅᴜᴄᴛ ᴄᴀᴛᴀʟᴏɢ\n"
        "⚡ ꜰᴀꜱᴛ & ꜱᴍᴏᴏᴛʜ ᴅᴇʟɪᴠᴇʀʏ\n"
        "🔐 ꜱᴇᴄᴜʀᴇ ᴏʀᴅᴇʀ ᴇxᴘᴇʀɪᴇɴᴄᴇ\n"
        "🎧 ᴅᴇᴅɪᴄᴀᴛᴇᴅ ᴄᴜꜱᴛᴏᴍᴇʀ ꜱᴜᴘᴘᴏʀᴛ\n\n"

        "━━━━━━━━━━━━━━━━━━\n"
        "✨ <b>ᴘʀᴇᴍɪᴜᴍ • ꜰᴀꜱᴛ • ꜱɪᴍᴘʟᴇ</b>\n\n"

        "👇 <b>ᴛᴀᴘ ᴀɴʏ ʙᴜᴛᴛᴏɴ ʙᴇʟᴏᴡ ᴛᴏ ʙᴇɢɪɴ.</b>"
    )


# ==========================================
# START COMMAND
# ==========================================

@dp.message(CommandStart())
async def start_command(message: Message):

    first_name = message.from_user.first_name or "User"

    await message.answer(
        get_welcome_text(first_name),
        reply_markup=get_main_keyboard(),
        parse_mode="HTML"
    )


# ==========================================
# MENU CONTENT
# ==========================================

responses = {

    "menu_shop": (
        "🛒 <b>ᴘʀᴏᴅᴜᴄᴛ ꜱᴛᴏʀᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "✨ ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ ᴏᴜʀ ᴅɪɢɪᴛᴀʟ ꜱᴛᴏʀᴇ!\n\n"

        "🛍️ ᴘʀᴇᴍɪᴜᴍ ᴘʀᴏᴅᴜᴄᴛ ᴄᴏʟʟᴇᴄᴛɪᴏɴ\n"
        "⚡ ꜰᴀꜱᴛ ᴅᴇʟɪᴠᴇʀʏ\n"
        "🔐 ꜱᴇᴄᴜʀᴇ ᴏʀᴅᴇʀ ᴇxᴘᴇʀɪᴇɴᴄᴇ\n\n"

        "📢 ᴘʀᴏᴅᴜᴄᴛ ᴄᴀᴛᴀʟᴏɢ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ."
    ),

    "menu_balance": (
        "💰 <b>ᴀᴅᴅ ʙᴀʟᴀɴᴄᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "👛 ᴍᴀɴᴀɢᴇ ʏᴏᴜʀ ꜱᴛᴏʀᴇ ʙᴀʟᴀɴᴄᴇ.\n\n"

        "💳 ʙᴀʟᴀɴᴄᴇ ᴛᴏᴘ-ᴜᴘ\n"
        "📋 ᴛʀᴀɴꜱᴀᴄᴛɪᴏɴ ʜɪꜱᴛᴏʀʏ\n\n"

        "📢 ʙᴀʟᴀɴᴄᴇ ꜱʏꜱᴛᴇᴍ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ."
    ),

    "menu_setup": (
        "📦 <b>ꜱᴇᴛᴜᴘ + ꜰɪʟᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "📁 ꜱᴇᴛᴜᴘ ɢᴜɪᴅᴇꜱ\n"
        "📂 ᴘʀᴏᴅᴜᴄᴛ ꜰɪʟᴇꜱ\n"
        "📖 ɪɴꜱᴛᴀʟʟᴀᴛɪᴏɴ ɪɴꜱᴛʀᴜᴄᴛɪᴏɴꜱ\n\n"

        "📢 ᴄᴏɴᴛᴇɴᴛ ᴡɪʟʟ ʙᴇ ᴀᴅᴅᴇᴅ ꜱᴏᴏɴ."
    ),

    "menu_profile": (
        "👤 <b>ᴍʏ ᴘʀᴏꜰɪʟᴇ + ᴋᴇʏ ʜɪꜱᴛᴏʀʏ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "🪪 ʏᴏᴜʀ ᴘᴇʀꜱᴏɴᴀʟ ꜱᴛᴏʀᴇ ᴘʀᴏꜰɪʟᴇ.\n\n"

        "📦 ᴘᴜʀᴄʜᴀꜱᴇ ʜɪꜱᴛᴏʀʏ\n"
        "🔑 ᴋᴇʏ ʜɪꜱᴛᴏʀʏ\n"
        "💰 ᴀᴄᴄᴏᴜɴᴛ ʙᴀʟᴀɴᴄᴇ\n\n"

        "📢 ᴘʀᴏꜰɪʟᴇ ꜱʏꜱᴛᴇᴍ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ."
    ),

    "menu_redeem": (
        "🎟️ <b>ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "🎁 ʜᴀᴠᴇ ᴀ ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ?\n\n"

        "ᴄᴏᴅᴇ ʀᴇᴅᴇᴍᴘᴛɪᴏɴ ꜱʏꜱᴛᴇᴍ "
        "ᴡɪʟʟ ʙᴇ ᴀᴅᴅᴇᴅ ꜱᴏᴏɴ."
    ),

    "menu_support": (
        "🆘 <b>ᴄᴜꜱᴛᴏᴍᴇʀ ꜱᴜᴘᴘᴏʀᴛ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "👋 ʜᴇʟʟᴏ! ɴᴇᴇᴅ ʜᴇʟᴘ?\n\n"

        "ɪꜰ ʏᴏᴜ ꜰᴀᴄᴇ ᴀɴʏ ɪꜱꜱᴜᴇ "
        "ᴡɪᴛʜ ᴏᴜʀ ꜱᴛᴏʀᴇ, ᴘʀᴏᴅᴜᴄᴛꜱ "
        "ᴏʀ ᴏʀᴅᴇʀꜱ, ꜰᴇᴇʟ ꜰʀᴇᴇ "
        "ᴛᴏ ᴄᴏɴᴛᴀᴄᴛ ᴏᴜʀ ᴛᴇᴀᴍ.\n\n"

        "💬 <b>ᴅɪʀᴇᴄᴛ ᴄᴏɴᴛᴀᴄᴛ:</b>\n\n"

        "👨‍💻 @BabuGamerXSeller\n"
        "👨‍💻 @PritamTown\n\n"

        "━━━━━━━━━━━━━━━━━━\n"
        "💚 ᴡᴇ ᴀʀᴇ ʜᴀᴘᴘʏ ᴛᴏ ʜᴇʟᴘ!\n\n"

        "ᴛʜᴀɴᴋ ʏᴏᴜ ꜰᴏʀ ᴄʜᴏᴏꜱɪɴɢ "
        "<b>ᴘʀɪᴛᴀᴍ x ʙᴀʙᴜ ꜱᴛᴏʀᴇ</b>."
    )
}


# ==========================================
# CALLBACK HANDLER
# HOME + ALL MENU BUTTONS
# ==========================================

@dp.callback_query(F.data.startswith("menu_"))
async def menu_handler(callback: CallbackQuery):

    data = callback.data

    # Back to main menu
    if data == "menu_home":

        first_name = callback.from_user.first_name or "User"

        await callback.message.edit_text(
            get_welcome_text(first_name),
            reply_markup=get_main_keyboard(),
            parse_mode="HTML"
        )

        await callback.answer()
        return

    # Check menu section
    section_text = responses.get(data)

    if section_text is None:
        await callback.answer("Invalid option!")
        return

    # Support has contact buttons
    if data == "menu_support":
        keyboard = get_support_keyboard()
    else:
        keyboard = get_back_keyboard()

    # Update existing message
    await callback.message.edit_text(
        section_text,
        reply_markup=keyboard,
        parse_mode="HTML"
    )

    await callback.answer()


# ==========================================
# MAIN
# ==========================================

async def main():

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
