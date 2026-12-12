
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
# ==========================================

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is missing!")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ==========================================
# BUTTON CREATOR
# ==========================================

def button(text, data, style="primary"):
    return InlineKeyboardButton(
        text=text,
        callback_data=data,
        style=style
    )


def url_button(text, url, style="success"):
    return InlineKeyboardButton(
        text=text,
        url=url,
        style=style
    )


def back_button(destination="home", label="⬅️ BACK"):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [button(label, destination, "danger")]
        ]
    )


# ==========================================
# MAIN MENU
# ==========================================

def main_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [button("🛒 Shop / Store Product", "shop", "primary")],
            [
                button("💰 Add Balance", "balance", "success"),
                button("📦 Setup + File", "setup", "primary")
            ],
            [
                button(
                    "👤 My Profile + Key History",
                    "profile",
                    "primary"
                )
            ],
            [
                button("🎟️ Redeem Code", "redeem", "primary"),
                button("🆘 Support", "support", "danger")
            ]
        ]
    )


# ==========================================
# SHOP MENU
# ==========================================

SHOP_TEXT = (
    "🛍️ <b>ꜱᴇʟᴇᴄᴛ ᴘʀᴏᴅᴜᴄᴛ ᴘᴀɴᴇʟ</b>\n"
    "━━━━━━━━━━━━━━━━━━━━\n\n"
    "🎯 <b>ᴄʜᴏᴏꜱᴇ ᴀ ꜱᴇʀᴠɪᴄᴇ ʏᴏᴜ ᴡᴀɴᴛ ᴛᴏ ᴇxᴘʟᴏʀᴇ:</b>"
)


def shop_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [button("📦 PANELS", "panels", "primary")],
            [button("❤️ FF LIKES", "fflikes", "primary")],
            [button("⬅️ BACK TO MAIN MENU", "home", "danger")]
        ]
    )


# ==========================================
# PANELS MENU
# ==========================================

PANELS_TEXT = (
    "🔍 <b>ꜱᴇʟᴇᴄᴛ ᴘʀᴏᴅᴜᴄᴛ ᴘᴀɴᴇʟ</b>\n"
    "━━━━━━━━━━━━━━━━━━━━\n\n"
    "👇 <b>ᴄʜᴏᴏꜱᴇ ᴀ ᴘᴀɴᴇʟ ᴄᴀᴛᴇɢᴏʀʏ:</b>"
)


def panels_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [button("📱 ANDROID NON ROOT PANEL", "android_nonroot", "primary")],
            [button("🛡️ ANDROID ROOT PANEL", "android_root", "primary")],
            [button("💻 PC PANEL", "pc_panel", "primary")],
            [button("🍎 IOS PANEL", "ios_panel", "primary")],
            [button("⬅️ BACK", "shop", "danger")]
        ]
    )


# ==========================================
# ANDROID NON-ROOT PRODUCTS
# ==========================================

NONROOT_PRODUCTS = [
    ("🎯 AIM HACK NON-ROOT", "nonroot_aim"),
    ("📲 DRIP CLIENT APK NON-ROOT", "nonroot_drip"),
    ("💧 DRIP Wire", "nonroot_wire"),
    ("⚡ JAAT MOD", "nonroot_jaat"),
    ("🔥 KEDA MOD", "nonroot_keda"),
    ("🌀 KYROX PANEL", "nonroot_kyrox"),
    ("💠 MYTH PANEL", "nonroot_myth"),
    ("👻 PHANTOM NON-ROOT", "nonroot_phantom"),
    ("🎮 PRIME HOOK NON-ROOT", "nonroot_prime"),
    ("🚀 REZZX PANEL", "nonroot_rezzx"),
    ("🛡️ SILENT CHEATS APK", "nonroot_silent"),
    ("✨ ZYRO NON-ROOT", "nonroot_zyro"),
]


def nonroot_keyboard():
    rows = []

    for i in range(0, len(NONROOT_PRODUCTS), 2):
        row = [
            button(
                NONROOT_PRODUCTS[i][0],
                NONROOT_PRODUCTS[i][1],
                "primary"
            )
        ]

        if i + 1 < len(NONROOT_PRODUCTS):
            row.append(
                button(
                    NONROOT_PRODUCTS[i + 1][0],
                    NONROOT_PRODUCTS[i + 1][1],
                    "primary"
                )
            )

        rows.append(row)

    rows.append([
        button("⬅️ BACK TO PANELS", "panels", "danger")
    ])

    return InlineKeyboardMarkup(inline_keyboard=rows)


NONROOT_TEXT = (
    "🛍️ <b>ᴀɴᴅʀᴏɪᴅ ɴᴏɴ-ʀᴏᴏᴛ ᴘᴀɴᴇʟꜱ</b>\n"
    "━━━━━━━━━━━━━━━━━━━━\n\n"
    "⚡ <b>ᴄʜᴏᴏꜱᴇ ʏᴏᴜʀ ᴘʀᴏᴅᴜᴄᴛ:</b>\n\n"
    "📌 ꜱᴇʟᴇᴄᴛ ᴀɴ ɪᴛᴇᴍ ʙᴇʟᴏᴡ ᴛᴏ ᴠɪᴇᴡ ɪᴛꜱ ᴅᴇᴛᴀɪʟꜱ."
)


# ==========================================
# OTHER PANEL CATEGORIES
# ==========================================

PANEL_TEXTS = {
    "android_root": (
        "🛡️ <b>ᴀɴᴅʀᴏɪᴅ ʀᴏᴏᴛ ᴘᴀɴᴇʟ</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "📦 ᴘʀᴏᴅᴜᴄᴛ ʟɪꜱᴛ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ."
    ),

    "pc_panel": (
        "💻 <b>ᴘᴄ ᴘᴀɴᴇʟ</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "📦 ᴘʀᴏᴅᴜᴄᴛ ʟɪꜱᴛ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ."
    ),

    "ios_panel": (
        "🍎 <b>ɪᴏꜱ ᴘᴀɴᴇʟ</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "📦 ᴘʀᴏᴅᴜᴄᴛ ʟɪꜱᴛ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ."
    )
}


# ==========================================
# FF LIKES
# ==========================================

FFLIKES_TEXT = (
    "❤️ <b>ꜰꜰ ʟɪᴋᴇꜱ</b>\n"
    "━━━━━━━━━━━━━━━━━━━━\n\n"
    "🚀 <b>ɢᴇᴛ 220+ ʟɪᴋᴇꜱ ᴏɴ ʏᴏᴜʀ "
    "ꜰʀᴇᴇ ꜰɪʀᴇ ᴘʀᴏꜰɪʟᴇ.</b>\n\n"
    "👇 ᴛᴀᴘ ᴛʜᴇ ʙᴜᴛᴛᴏɴ ʙᴇʟᴏᴡ ᴛᴏ ᴘʟᴀᴄᴇ ʏᴏᴜʀ ᴏʀᴅᴇʀ."
)


def fflikes_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                button(
                    "💚 Get 220+ Likes - ₹20",
                    "buy_likes",
                    "success"
                )
            ],
            [button("⬅️ BACK", "shop", "danger")]
        ]
    )


# ==========================================
# SUPPORT
# ==========================================

def support_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                url_button(
                    "👨‍💻 CONTACT SUPPORT 1",
                    "https://t.me/BabuGamerXSeller"
                )
            ],
            [
                url_button(
                    "👨‍💻 CONTACT SUPPORT 2",
                    "https://t.me/PritamTown"
                )
            ],
            [
                button(
                    "⬅️ BACK TO MAIN MENU",
                    "home",
                    "danger"
                )
            ]
        ]
    )


# ==========================================
# WELCOME TEXT
# ==========================================

def welcome_text(name):
    name = escape(name or "User")

    return (
        "🏪 <b>ᴘʀɪᴛᴀᴍ x ʙᴀʙᴜ ꜱᴛᴏʀᴇ</b> 🏪\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"

        f"👋 <b>ʜᴇʟʟᴏ, {name.upper()}!</b>\n\n"

        "🔑 <b>ᴘʀᴇᴍɪᴜᴍ ᴅɪɢɪᴛᴀʟ ᴋᴇʏꜱ</b>\n\n"

        "🛍️ ᴡɪᴅᴇ ᴘʀᴏᴅᴜᴄᴛ ᴄᴀᴛᴀʟᴏɢ\n"
        "⚡ ꜰᴀꜱᴛ & ꜱᴍᴏᴏᴛʜ ᴅᴇʟɪᴠᴇʀʏ\n"
        "🔐 ꜱᴇᴄᴜʀᴇ ᴏʀᴅᴇʀ ᴇxᴘᴇʀɪᴇɴᴄᴇ\n"
        "🎧 ᴅᴇᴅɪᴄᴀᴛᴇᴅ ᴄᴜꜱᴛᴏᴍᴇʀ ꜱᴜᴘᴘᴏʀᴛ\n\n"

        "━━━━━━━━━━━━━━━━━━━━\n"
        "✨ <b>ᴘʀᴇᴍɪᴜᴍ • ꜰᴀꜱᴛ • ꜱɪᴍᴘʟᴇ</b>\n\n"

        "👇 <b>ᴄʜᴏᴏꜱᴇ ʏᴏᴜʀ ᴅᴇꜱɪʀᴇᴅ ᴏᴘᴛɪᴏɴ.</b>"
    )


# ==========================================
# OTHER MENU TEXTS
# ==========================================

OTHER_TEXTS = {
    "balance": (
        "💰 <b>ᴀᴅᴅ ʙᴀʟᴀɴᴄᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "👛 ʙᴀʟᴀɴᴄᴇ ᴛᴏᴘ-ᴜᴘ ꜱᴇᴄᴛɪᴏɴ.\n\n"
        "📢 ᴘᴀʏᴍᴇɴᴛ ꜱʏꜱᴛᴇᴍ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ."
    ),

    "setup": (
        "📦 <b>ꜱᴇᴛᴜᴘ + ꜰɪʟᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "📁 ꜱᴇᴛᴜᴘ ɢᴜɪᴅᴇꜱ\n"
        "📂 ᴘʀᴏᴅᴜᴄᴛ ꜰɪʟᴇꜱ\n"
        "📖 ɪɴꜱᴛᴀʟʟᴀᴛɪᴏɴ ɢᴜɪᴅᴇꜱ\n\n"
        "📢 ᴄᴏɴᴛᴇɴᴛ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ."
    ),

    "profile": (
        "👤 <b>ᴍʏ ᴘʀᴏꜰɪʟᴇ + ᴋᴇʏ ʜɪꜱᴛᴏʀʏ</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "🪪 ʏᴏᴜʀ ᴘʀᴏꜰɪʟᴇ\n"
        "📦 ᴏʀᴅᴇʀ ʜɪꜱᴛᴏʀʏ\n"
        "🔑 ᴋᴇʏ ʜɪꜱᴛᴏʀʏ\n"
        "💰 ᴀᴄᴄᴏᴜɴᴛ ʙᴀʟᴀɴᴄᴇ\n\n"
        "📢 ᴘʀᴏꜰɪʟᴇ ꜱʏꜱᴛᴇᴍ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ."
    ),

    "redeem": (
        "🎟️ <b>ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "🎁 ʀᴇᴅᴇᴇᴍ ʏᴏᴜʀ ᴄᴏᴅᴇ ʜᴇʀᴇ.\n\n"
        "📢 ʀᴇᴅᴇᴇᴍ ꜱʏꜱᴛᴇᴍ ᴄᴏᴍɪɴɢ ꜱᴏᴏɴ."
    ),

    "support": (
        "🆘 <b>ᴄᴜꜱᴛᴏᴍᴇʀ ꜱᴜᴘᴘᴏʀᴛ</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "👋 ʜᴇʟʟᴏ! ɴᴇᴇᴅ ʜᴇʟᴘ?\n\n"
        "ɪꜰ ʏᴏᴜ ꜰᴀᴄᴇ ᴀɴʏ ɪꜱꜱᴜᴇ "
        "ᴡɪᴛʜ ᴏᴜʀ ꜱᴛᴏʀᴇ, ᴘʀᴏᴅᴜᴄᴛꜱ "
        "ᴏʀ ᴏʀᴅᴇʀꜱ, ᴄᴏɴᴛᴀᴄᴛ ᴏᴜʀ ᴛᴇᴀᴍ.\n\n"
        "💬 <b>ᴅɪʀᴇᴄᴛ ᴄᴏɴᴛᴀᴄᴛ:</b>\n"
        "👨‍💻 @BabuGamerXSeller\n"
        "👨‍💻 @PritamTown\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        "💚 ᴡᴇ ᴀʀᴇ ʜᴀᴘᴘʏ ᴛᴏ ʜᴇʟᴘ!"
    )
}


# ==========================================
# START COMMAND
# ==========================================

@dp.message(CommandStart())
async def start_command(message: Message):
    name = message.from_user.first_name or "User"

    await message.answer(
        welcome_text(name),
        reply_markup=main_keyboard(),
        parse_mode="HTML"
    )


# ==========================================
# SAFE PAGE EDIT
# ==========================================

async def show_page(callback, text, keyboard):
    try:
        await callback.message.edit_text(
            text,
            reply_markup=keyboard,
            parse_mode="HTML"
        )
    except Exception as error:
        if "message is not modified" not in str(error).lower():
            logging.exception("Menu update failed: %s", error)

    await callback.answer()


# ==========================================
# MAIN MENU
# ==========================================

@dp.callback_query(F.data == "home")
async def go_home(callback: CallbackQuery):
    name = callback.from_user.first_name or "User"

    await show_page(
        callback,
        welcome_text(name),
        main_keyboard()
    )


# ==========================================
# SHOP
# ==========================================

@dp.callback_query(F.data == "shop")
async def open_shop(callback: CallbackQuery):
    await show_page(
        callback,
        SHOP_TEXT,
        shop_keyboard()
    )


# ==========================================
# PANELS
# ==========================================

@dp.callback_query(F.data == "panels")
async def open_panels(callback: CallbackQuery):
    await show_page(
        callback,
        PANELS_TEXT,
        panels_keyboard()
    )


# ==========================================
# ANDROID NON-ROOT
# ==========================================

@dp.callback_query(F.data == "android_nonroot")
async def open_nonroot(callback: CallbackQuery):
    await show_page(
        callback,
        NONROOT_TEXT,
        nonroot_keyboard()
    )


# ==========================================
# NON-ROOT PRODUCT DETAILS
# ==========================================

@dp.callback_query(F.data.startswith("nonroot_"))
async def open_nonroot_product(callback: CallbackQuery):

    selected = next(
        (
            title for title, data in NONROOT_PRODUCTS
            if data == callback.data
        ),
        None
    )

    if not selected:
        await callback.answer("Product not found!", show_alert=True)
        return

    product_text = (
        f"📦 <b>{escape(selected)}</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "📝 ᴘʀᴏᴅᴜᴄᴛ ᴅᴇᴛᴀɪʟꜱ\n\n"
        "💰 ᴘʀɪᴄᴇ: ᴛᴏ ʙᴇ ᴀᴅᴅᴇᴅ\n"
        "📦 ᴀᴠᴀɪʟᴀʙɪʟɪᴛʏ: ᴛᴏ ʙᴇ ᴜᴘᴅᴀᴛᴇᴅ\n\n"
        "📢 ᴘᴀᴄᴋᴀɢᴇ ᴅᴇᴛᴀɪʟꜱ ᴡɪʟʟ ʙᴇ ᴀᴅᴅᴇᴅ ꜱᴏᴏɴ."
    )

    await show_page(
        callback,
        product_text,
        back_button(
            "android_nonroot",
            "⬅️ BACK TO NON-ROOT"
        )
    )


# ==========================================
# OTHER PANEL CATEGORIES
# ==========================================

@dp.callback_query(F.data.in_(PANEL_TEXTS.keys()))
async def open_panel_category(callback: CallbackQuery):

    await show_page(
        callback,
        PANEL_TEXTS[callback.data],
        back_button("panels", "⬅️ BACK TO PANELS")
    )


# ==========================================
# FF LIKES
# ==========================================

@dp.callback_query(F.data == "fflikes")
async def open_fflikes(callback: CallbackQuery):

    await show_page(
        callback,
        FFLIKES_TEXT,
        fflikes_keyboard()
    )


@dp.callback_query(F.data == "buy_likes")
async def buy_likes(callback: CallbackQuery):

    await show_page(
        callback,
        (
            "❤️ <b>220+ FF LIKES</b>\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            "💰 ᴘʀɪᴄᴇ: ₹20\n\n"
            "📢 ᴏʀᴅᴇʀɪɴɢ ꜱʏꜱᴛᴇᴍ ɪꜱ ɴᴏᴛ ᴀᴄᴛɪᴠᴇ ʏᴇᴛ.\n"
            "💬 ᴘʟᴇᴀꜱᴇ ᴄᴏɴᴛᴀᴄᴛ ꜱᴜᴘᴘᴏʀᴛ."
        ),
        back_button("fflikes", "⬅️ BACK TO FF LIKES")
    )


# ==========================================
# OTHER MAIN MENU BUTTONS
# ==========================================

@dp.callback_query(F.data.in_(OTHER_TEXTS.keys()))
async def other_menu(callback: CallbackQuery):

    data = callback.data

    keyboard = (
        support_keyboard()
        if data == "support"
        else back_button("home", "⬅️ BACK TO MAIN MENU")
    )

    await show_page(
        callback,
        OTHER_TEXTS[data],
        keyboard
    )


# ==========================================
# MAIN
# ==========================================

async def main():
    logging.info("Starting Pritam X Babu Store...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
