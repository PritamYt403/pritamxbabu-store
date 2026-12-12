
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
                url_button(
                    "📦 Setup + File",
                    "https://t.me/pritamxbabustoresetup",
                    "success"
                )
            ],
            [button("👤 My Profile", "profile", "primary")],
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
    ("🎯 AIM HACK NON-ROOT", "aim"),
    ("📲 DRIP CLIENT APK NON-ROOT", "drip_client"),
    ("💧 DRIP WIRE", "drip_wire"),
    ("⚡ JAAT MOD", "jaat"),
    ("🔥 KEEDA MOD", "keeda"),
    ("🌀 KYROX MOD", "kyrox"),
    ("💠 MYTH PANEL", "myth"),
    ("👻 PHANTOM NON-ROOT", "phantom"),
    ("🎮 PRIME HOOK", "prime"),
    ("🚀 REZZX PANEL", "rezzx"),
    ("🛡️ SILENT CHEATS", "silent"),
    ("✨ ZYRRO PANEL", "zyrro"),
]


def nonroot_keyboard():
    rows = []

    for i in range(0, len(NONROOT_PRODUCTS), 2):
        row = [
            button(
                NONROOT_PRODUCTS[i][0],
                "product_" + NONROOT_PRODUCTS[i][1],
                "primary"
            )
        ]

        if i + 1 < len(NONROOT_PRODUCTS):
            row.append(
                button(
                    NONROOT_PRODUCTS[i + 1][0],
                    "product_" + NONROOT_PRODUCTS[i + 1][1],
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
    "📌 ꜱᴇʟᴇᴄᴛ ᴀɴ ɪᴛᴇᴍ ʙᴇʟᴏᴡ ᴛᴏ ᴠɪᴇᴡ ɪᴛꜱ ᴘᴀᴄᴋᴀɢᴇꜱ."
)


# ==========================================
# PACKAGE DATABASE
# Format: (Duration, Price)
# ==========================================

PACKAGES = {

    "aim": [
        ("1 Hour", 25),
        ("3 Hours", 40),
        ("6 Hours", 65),
        ("12 Hours", 90),
        ("1 Day", 135),
        ("3 Days", 199),
        ("7 Days", 299),
        ("1 Month", 899),
    ],

    "drip_client": [
        ("1 Day", 49),
        ("3 Days", 115),
        ("7 Days", 219),
        ("15 Days", 349),
        ("30 Days", 449),
    ],

    "drip_wire": [
        ("6 Hours", 50),
        ("12 Hours", 90),
        ("1 Day", 159),
        ("7 Days", 299),
    ],

    "jaat": [
        ("2 Hours", 35),
        ("6 Hours", 79),
        ("1 Day", 129),
        ("3 Days", 199),
        ("7 Days", 385),
    ],

    "keeda": [
        ("1 Hour", 25),
        ("6 Hours", 55),
        ("12 Hours", 75),
        ("1 Day", 149),
        ("3 Days", 249),
        ("7 Days", 341),
    ],

    "kyrox": [
        ("5 Hours", 39),
        ("12 Hours", 69),
        ("1 Day", 92),
        ("7 Days", 284),
        ("14 Days", 319),
        ("30 Days", 957),
    ],

    "myth": [
        ("1 Hour", 20),
        ("3 Hours", 39),
        ("6 Hours", 69),
        ("12 Hours", 90),
    ],

    "phantom": [
        ("1 Hour", 25),
        ("3 Hours", 40),
        ("6 Hours", 69),
        ("12 Hours", 90),
        ("1 Day", 149),
        ("3 Days", 239),
        ("7 Days", 369),
        ("30 Days", 899),
    ],

    "prime": [
        ("1 Day", 40),
        ("3 Days", 92),
        ("7 Days", 189),
    ],

    "rezzx": [
        ("1 Hour", 20),
        ("2 Hours", 38),
        ("3 Hours", 55),
        ("6 Hours", 79),
        ("12 Hours", 129),
        ("1 Day", 167),
    ],

    "silent": [
        ("1 Day", 80),
        ("3 Days", 163),
        ("7 Days", 225),
        ("14 Days", 360),
        ("28 Days", 799),
    ],

    "zyrro": [
        ("1 Hour", 15),
        ("3 Hours", 33),
        ("6 Hours", 69),
        ("1 Day", 135),
    ],
}


# ==========================================
# PRODUCT NAME DATABASE
# ==========================================

PRODUCT_NAMES = {
    slug: name
    for name, slug in NONROOT_PRODUCTS
}


# ==========================================
# PACKAGE KEYBOARD
# ==========================================

def package_keyboard(slug):
    rows = []

    for index, (duration, price) in enumerate(PACKAGES[slug]):
        rows.append([
            button(
                f"🛒 BUY NOW | {duration} - ₹{price}",
                f"buy_{slug}_{index}",
                "success"
            )
        ])

    rows.append([
        button(
            "⬅️ BACK TO NON-ROOT",
            "android_nonroot",
            "danger"
        )
    ])

    return InlineKeyboardMarkup(inline_keyboard=rows)


# ==========================================
# PACKAGE PAGE TEXT
# ==========================================

def package_text(slug):
    name = PRODUCT_NAMES[slug]

    lines = [
        f"📦 <b>{escape(name)}</b>",
        "━━━━━━━━━━━━━━━━━━━━",
        "",
        "💎 <b>ꜱᴇʟᴇᴄᴛ ʏᴏᴜʀ ᴘᴀᴄᴋᴀɢᴇ</b>",
        "",
    ]

    for duration, price in PACKAGES[slug]:
        lines.append(f"⏱️ {duration}  —  ₹{price}")

    lines.extend([
        "",
        "━━━━━━━━━━━━━━━━━━━━",
        "👇 <b>ᴄʜᴏᴏꜱᴇ ʏᴏᴜʀ ᴘᴀᴄᴋᴀɢᴇ ʙᴇʟᴏᴡ.</b>"
    ])

    return "\n".join(lines)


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

    "profile": (
        "👤 <b>ᴍʏ ᴘʀᴏꜰɪʟᴇ</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "🪪 ʏᴏᴜʀ ᴘʀᴏꜰɪʟᴇ\n"
        "📦 ᴏʀᴅᴇʀ ʜɪꜱᴛᴏʀʏ\n"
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
    await show_page(callback, SHOP_TEXT, shop_keyboard())


# ==========================================
# PANELS
# ==========================================

@dp.callback_query(F.data == "panels")
async def open_panels(callback: CallbackQuery):
    await show_page(callback, PANELS_TEXT, panels_keyboard())


# ==========================================
# ANDROID NON-ROOT
# ==========================================

@dp.callback_query(F.data == "android_nonroot")
async def open_nonroot(callback: CallbackQuery):
    await show_page(callback, NONROOT_TEXT, nonroot_keyboard())


# ==========================================
# OPEN PRODUCT PACKAGE PAGE
# ==========================================

@dp.callback_query(F.data.startswith("product_"))
async def open_product(callback: CallbackQuery):
    slug = callback.data.replace("product_", "", 1)

    if slug not in PACKAGES:
        await callback.answer("Product not found!", show_alert=True)
        return

    await show_page(
        callback,
        package_text(slug),
        package_keyboard(slug)
    )


# ==========================================
# BUY NOW PLACEHOLDER
# ==========================================

@dp.callback_query(F.data.startswith("buy_"))
async def buy_package(callback: CallbackQuery):
    await callback.answer(
        "🛒 Ordering system coming soon!",
        show_alert=True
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
    await show_page(callback, FFLIKES_TEXT, fflikes_keyboard())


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
