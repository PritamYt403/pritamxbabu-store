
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
    ReplyKeyboardRemove,
)

# ==========================================
# PRITAM X BABU STORE
# PREMIUM INLINE MENU VERSION
# ==========================================

BOT_TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ==========================================
# MAIN MENU
# ==========================================

main_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🛒 ᴘʀᴏᴅᴜᴄᴛ ꜱᴛᴏʀᴇ",
                callback_data="menu_shop"
            )
        ],
        [
            InlineKeyboardButton(
                text="💰 ᴀᴅᴅ ʙᴀʟᴀɴᴄᴇ",
                callback_data="menu_balance"
            ),
            InlineKeyboardButton(
                text="📦 ꜱᴇᴛᴜᴘ + ꜰɪʟᴇ",
                callback_data="menu_setup"
            )
        ],
        [
            InlineKeyboardButton(
                text="👤 ᴍʏ ᴘʀᴏꜰɪʟᴇ + ᴋᴇʏ ʜɪꜱᴛᴏʀʏ",
                callback_data="menu_profile"
            )
        ],
        [
            InlineKeyboardButton(
                text="🎟️ ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ",
                callback_data="menu_redeem"
            ),
            InlineKeyboardButton(
                text="🆘 ꜱᴜᴘᴘᴏʀᴛ",
                callback_data="menu_support"
            )
        ]
    ]
)


# ==========================================
# BACK BUTTON
# ==========================================

back_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⬅️ ʙᴀᴄᴋ ᴛᴏ ᴍᴀɪɴ ᴍᴇɴᴜ",
                callback_data="menu_home"
            )
        ]
    ]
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

    # Remove the old Reply Keyboard if one was previously shown.
    await message.answer(
        " ",
        reply_markup=ReplyKeyboardRemove()
    )


# ==========================================
# CUSTOMER SUPPORT
# ==========================================

@dp.callback_query(F.data == "menu_support")
async def support_handler(callback: CallbackQuery):

    support_text = (
        "🆘 <b>ᴄᴜꜱᴛᴏᴍᴇʀ ꜱᴜᴘᴘᴏʀᴛ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "👋 ʜᴇʟʟᴏ! ɴᴇᴇᴅ ʜᴇʟᴘ?\n\n"

        "ɪꜰ ʏᴏᴜ ꜰᴀᴄᴇ ᴀɴʏ ɪꜱꜱᴜᴇ "
        "ᴡɪᴛʜ ᴏᴜʀ ꜱᴛᴏʀᴇ, ᴘʀᴏᴅᴜᴄᴛꜱ "
        "ᴏʀ ᴏʀᴅᴇʀꜱ, ꜰᴇᴇʟ ꜰʀᴇᴇ "
        "ᴛᴏ ᴄᴏɴᴛᴀᴄᴛ ᴏᴜʀ ᴛᴇᴀᴍ.\n\n"

        "💬 <b>ᴅɪʀᴇᴄᴛ ᴄᴏɴᴛᴀᴄᴛ</b>\n\n"

        "👨‍💻 @BabuGamerXSeller\n"
        "👨‍💻 @PritamTown\n\n"

        "━━━━━━━━━━━━━━━━━━\n"
        "💚 ᴡᴇ ᴀʀᴇ ʜᴀᴘᴘʏ ᴛᴏ ʜᴇʟᴘ!\n\n"

        "ᴛʜᴀɴᴋ ʏᴏᴜ ꜰᴏʀ ᴄʜᴏᴏꜱɪɴɢ "
        "<b>ᴘʀɪᴛᴀᴍ x ʙᴀʙᴜ ꜱᴛᴏʀᴇ</b>."
    )

    support_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="👨‍💻 ᴄᴏɴᴛᴀᴄᴛ ꜱᴜᴘᴘᴏʀᴛ 1",
                    url="https://t.me/BabuGamerXSeller"
                )
            ],
            [
                InlineKeyboardButton(
                    text="👨‍💻 ᴄᴏɴᴛᴀᴄᴛ ꜱᴜᴘᴘᴏʀᴛ 2",
                    url="https://t.me/PritamTown"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ ʙᴀᴄᴋ ᴛᴏ ᴍᴀɪɴ ᴍᴇɴᴜ",
                    callback_data="menu_home"
                )
            ]
        ]
    )

    await callback.answer()

    await callback.message.edit_text(
        support_text,
        reply_markup=support_keyboard,
        parse_mode="HTML"
    )


# ==========================================
# OTHER MENU SECTIONS
# ==========================================

responses = {

    "menu_shop": (
        "🛒 <b>ᴘʀᴏᴅᴜᴄᴛ ꜱᴛᴏʀᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "✨ ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ ᴏᴜʀ ᴅɪɢɪᴛᴀʟ ꜱᴛᴏʀᴇ!\n\n"
        "🛍️ ʙʀᴏᴡꜱᴇ ᴏᴜʀ ᴘʀᴇᴍɪᴜᴍ "
        "ᴘʀᴏᴅᴜᴄᴛ ᴄᴏʟʟᴇᴄᴛɪᴏɴ.\n\n"
        "⚡ ᴘʀᴏᴅᴜᴄᴛ ᴄᴀᴛᴀʟᴏɢ "
        "ᴡɪʟʟ ʙᴇ ᴀᴠᴀɪʟᴀʙʟᴇ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💎 ᴘʀᴇᴍɪᴜᴍ ꜱᴛᴏʀᴇ ᴇxᴘᴇʀɪᴇɴᴄᴇ"
    ),

    "menu_balance": (
        "💰 <b>ᴀᴅᴅ ʙᴀʟᴀɴᴄᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "👛 ᴍᴀɴᴀɢᴇ ʏᴏᴜʀ ꜱᴛᴏʀᴇ "
        "ʙᴀʟᴀɴᴄᴇ.\n\n"
        "💳 ʙᴀʟᴀɴᴄᴇ ᴀɴᴅ ᴛʀᴀɴꜱᴀᴄᴛɪᴏɴ "
        "ᴏᴘᴛɪᴏɴꜱ ᴡɪʟʟ ʙᴇ ᴀᴅᴅᴇᴅ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💛 ᴛʜᴀɴᴋ ʏᴏᴜ!"
    ),

    "menu_setup": (
        "📦 <b>ꜱᴇᴛᴜᴘ + ꜰɪʟᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "📁 ʏᴏᴜʀ ꜱᴇᴛᴜᴘ ɢᴜɪᴅᴇꜱ "
        "ᴀɴᴅ ᴘʀᴏᴅᴜᴄᴛ ꜰɪʟᴇꜱ ᴡɪʟʟ "
        "ʙᴇ ᴀᴠᴀɪʟᴀʙʟᴇ ʜᴇʀᴇ.\n\n"
        "⚡ ᴄᴏɴᴛᴇɴᴛ ᴡɪʟʟ ʙᴇ ᴀᴅᴅᴇᴅ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💚 ꜱᴛᴀʏ ᴜᴘᴅᴀᴛᴇᴅ!"
    ),

    "menu_profile": (
        "👤 <b>ᴍʏ ᴘʀᴏꜰɪʟᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🪪 ʏᴏᴜʀ ᴘᴇʀꜱᴏɴᴀʟ ꜱᴛᴏʀᴇ ᴘʀᴏꜰɪʟᴇ.\n\n"
        "📦 ᴘᴜʀᴄʜᴀꜱᴇ ʜɪꜱᴛᴏʀʏ\n"
        "🔑 ᴋᴇʏ ʜɪꜱᴛᴏʀʏ\n"
        "💰 ᴀᴄᴄᴏᴜɴᴛ ʙᴀʟᴀɴᴄᴇ\n\n"
        "⚡ ᴘʀᴏꜰɪʟᴇ ꜱʏꜱᴛᴇᴍ "
        "ᴡɪʟʟ ʙᴇ ᴀᴅᴅᴇᴅ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💙 ʏᴏᴜʀ ᴀᴄᴄᴏᴜɴᴛ"
    ),

    "menu_redeem": (
        "🎟️ <b>ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🎁 ʜᴀᴠᴇ ᴀ ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ?\n\n"
        "ᴛʜᴇ ᴄᴏᴅᴇ ʀᴇᴅᴇᴍᴘᴛɪᴏɴ "
        "ꜱʏꜱᴛᴇᴍ ᴡɪʟʟ ʙᴇ ᴀᴠᴀɪʟᴀʙʟᴇ ꜱᴏᴏɴ.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "❤️ ɢᴏᴏᴅ ʟᴜᴄᴋ!"
    )
}


# ==========================================
# MENU CALLBACK HANDLER
# ==========================================

@dp.callback_query(F.data.startswith("menu_"))
async def menu_handler(callback: CallbackQuery):

    text = responses.get(callback.data)

    if text is None:
        await callback.answer()
        return

    await callback.answer()

    await callback.message.edit_text(
        text,
        reply_markup=back_keyboard,
        parse_mode="HTML"
    )


# ==========================================
# BACK TO MAIN MENU
# ==========================================

@dp.callback_query(F.data == "menu_home")
async def back_to_home(callback: CallbackQuery):

    first_name = callback.from_user.first_name or "User"

    await callback.answer()

    await callback.message.edit_text(
        get_welcome_text(first_name),
        reply_markup=main_keyboard,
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
