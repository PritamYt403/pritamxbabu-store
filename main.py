
import asyncio
import logging
import os
from html import escape
from datetime import datetime, timezone

import httpx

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
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SECRET_KEY = os.getenv("SUPABASE_SECRET_KEY")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is missing!")

if not SUPABASE_URL or not SUPABASE_SECRET_KEY:
    raise RuntimeError("Supabase environment variables are missing!")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ==========================================
# SUPABASE HELPERS
# ==========================================

def supabase_headers():
    return {
        "apikey": SUPABASE_SECRET_KEY,
        "Authorization": f"Bearer {SUPABASE_SECRET_KEY}",
        "Content-Type": "application/json",
    }


async def save_user_to_supabase(user):
    url = f"{SUPABASE_URL.rstrip('/')}/rest/v1/store_users"

    headers = {
        **supabase_headers(),
        "Prefer": "resolution=merge-duplicates,return=minimal",
    }

    now = datetime.now(timezone.utc).isoformat()

    payload = {
        "telegram_id": user.id,
        "username": user.username,
        "full_name": user.full_name,
        "updated_at": now,
        "last_seen": now,
    }

    async with httpx.AsyncClient(timeout=20) as client:
        response = await client.post(
            url,
            params={"on_conflict": "telegram_id"},
            headers=headers,
            json=payload,
        )

        if response.status_code >= 400:
            logging.error("SUPABASE SYNC ERROR: %s", response.text[:2000])

        response.raise_for_status()


async def get_user_profile(telegram_id):
    url = f"{SUPABASE_URL.rstrip('/')}/rest/v1/store_users"

    params = {
        "select": "telegram_id,username,full_name,balance",
        "telegram_id": f"eq.{telegram_id}",
        "limit": "1",
    }

    async with httpx.AsyncClient(timeout=20) as client:
        response = await client.get(
            url,
            params=params,
            headers=supabase_headers(),
        )

        response.raise_for_status()
        data = response.json()

    return data[0] if data else None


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
# PROFILE SYSTEM
# ==========================================

def profile_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [button("🔄 Refresh Profile", "profile", "success")],
            [button("⬅️ BACK TO MAIN MENU", "home", "danger")]
        ]
    )


def format_profile(profile, telegram_user):
    full_name = escape(
        str(profile.get("full_name") or telegram_user.full_name)
    )

    username = profile.get("username") or telegram_user.username

    username_text = (
        f"@{escape(str(username))}"
        if username
        else "Not set"
    )

    telegram_id = escape(str(profile.get("telegram_id") or telegram_user.id))

    try:
        balance = float(profile.get("balance") or 0)
    except (ValueError, TypeError):
        balance = 0.0

    return (
        "👤 <b>MY PROFILE</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        f"🪪 <b>Name:</b> {full_name}\n\n"
        f"🆔 <b>Telegram ID:</b> <code>{telegram_id}</code>\n\n"
        f"🔗 <b>Username:</b> {username_text}\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        f"💰 <b>Account Balance: ₹{balance:,.2f}</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "🔄 Tap Refresh Profile to get your latest balance."
    )


# ==========================================
# ADD BALANCE MENU
# ==========================================

def balance_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                button("₹30", "deposit_30", "success"),
                button("₹50", "deposit_50", "success")
            ],
            [
                button("₹100", "deposit_100", "success"),
                button("₹200", "deposit_200", "success")
            ],
            [
                button("₹500", "deposit_500", "success"),
                button("₹1000", "deposit_1000", "success")
            ],
            [
                button("✏️ Custom Amount", "custom_amount", "primary")
            ],
            [
                button("⬅️ Back", "home", "danger")
            ]
        ]
    )


def deposit_text():
    return (
        "💳 <b>- UPI DEPOSIT - 💳</b>\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        "💰 <b>Select amount to deposit:</b>\n\n"
        "👇 Choose an amount below."
    )


pending_custom_amount = set()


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
# ==========================================

PACKAGES = {
    "aim": [
        ("1 Hour", 25), ("3 Hours", 40), ("6 Hours", 65),
        ("12 Hours", 90), ("1 Day", 135), ("3 Days", 199),
        ("7 Days", 299), ("1 Month", 899),
    ],
    "drip_client": [
        ("1 Day", 49), ("3 Days", 115), ("7 Days", 219),
        ("15 Days", 349), ("30 Days", 449),
    ],
    "drip_wire": [
        ("6 Hours", 50), ("12 Hours", 90),
        ("1 Day", 159), ("7 Days", 299),
    ],
    "jaat": [
        ("2 Hours", 35), ("6 Hours", 79), ("1 Day", 129),
        ("3 Days", 199), ("7 Days", 385),
    ],
    "keeda": [
        ("1 Hour", 25), ("6 Hours", 55), ("12 Hours", 75),
        ("1 Day", 149), ("3 Days", 249), ("7 Days", 341),
    ],
    "kyrox": [
        ("5 Hours", 39), ("12 Hours", 69), ("1 Day", 92),
        ("7 Days", 284), ("14 Days", 319), ("30 Days", 957),
    ],
    "myth": [
        ("1 Hour", 20), ("3 Hours", 39), ("6 Hours", 69),
        ("12 Hours", 90),
    ],
    "phantom": [
        ("1 Hour", 25), ("3 Hours", 40), ("6 Hours", 69),
        ("12 Hours", 90), ("1 Day", 149), ("3 Days", 239),
        ("7 Days", 369), ("30 Days", 899),
    ],
    "prime": [
        ("1 Day", 40), ("3 Days", 92), ("7 Days", 189),
    ],
    "rezzx": [
        ("1 Hour", 20), ("2 Hours", 38), ("3 Hours", 55),
        ("6 Hours", 79), ("12 Hours", 129), ("1 Day", 167),
    ],
    "silent": [
        ("1 Day", 80), ("3 Days", 163), ("7 Days", 225),
        ("14 Days", 360), ("28 Days", 799),
    ],
    "zyrro": [
        ("1 Hour", 15), ("3 Hours", 33), ("6 Hours", 69),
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
        button("⬅️ BACK TO NON-ROOT", "android_nonroot", "danger")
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
            [button("💚 Get 220+ Likes - ₹20", "buy_likes", "success")],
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
                button("⬅️ BACK TO MAIN MENU", "home", "danger")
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
    "balance": deposit_text(),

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

    try:
        await save_user_to_supabase(message.from_user)
    except Exception:
        logging.exception("Supabase user sync failed")
        await message.answer(
            "⚠️ Could not connect to the account database. Please try again later."
        )
        return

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
    pending_custom_amount.discard(callback.from_user.id)

    name = callback.from_user.first_name or "User"

    await show_page(
        callback,
        welcome_text(name),
        main_keyboard()
    )


# ==========================================
# PROFILE HANDLER
# ==========================================

@dp.callback_query(F.data == "profile")
async def open_profile(callback: CallbackQuery):
    await callback.answer("Loading your profile...")

    try:
        await save_user_to_supabase(callback.from_user)

        profile = await get_user_profile(callback.from_user.id)

        if not profile:
            await callback.message.answer(
                "❌ Profile not found. Please send /start again."
            )
            return

        await callback.message.edit_text(
            format_profile(profile, callback.from_user),
            reply_markup=profile_keyboard(),
            parse_mode="HTML"
        )

    except Exception:
        logging.exception("Profile loading failed")

        await callback.message.answer(
            "⚠️ Could not load your profile right now. Please try again."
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
# BALANCE DEPOSIT HANDLERS
# ==========================================

@dp.callback_query(F.data == "balance")
async def open_balance(callback: CallbackQuery):
    pending_custom_amount.discard(callback.from_user.id)

    await show_page(
        callback,
        deposit_text(),
        balance_keyboard()
    )


@dp.callback_query(F.data.startswith("deposit_"))
async def select_deposit(callback: CallbackQuery):
    amount = int(callback.data.split("_")[1])

    await callback.answer(
        f"₹{amount} selected. Payment system coming soon!",
        show_alert=True
    )


@dp.callback_query(F.data == "custom_amount")
async def custom_amount(callback: CallbackQuery):
    pending_custom_amount.add(callback.from_user.id)

    await show_page(
        callback,
        (
            "✏️ <b>CUSTOM DEPOSIT</b>\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            "💰 Enter your deposit amount.\n\n"
            "📌 Minimum: ₹15\n"
            "📌 Maximum: ₹5000\n\n"
            "👇 Send your desired amount now."
        ),
        back_button("balance", "⬅️ BACK")
    )


@dp.message(F.text)
async def receive_custom_amount(message: Message):
    user_id = message.from_user.id

    if user_id not in pending_custom_amount:
        return

    value = message.text.strip()

    if not value.isdigit():
        await message.answer("❌ Please enter a valid whole number.")
        return

    amount = int(value)

    if amount < 15:
        await message.answer("❌ Minimum deposit amount is ₹15.")
        return

    if amount > 5000:
        await message.answer("❌ Maximum deposit amount is ₹5000.")
        return

    pending_custom_amount.discard(user_id)

    await message.answer(
        (
            "💳 <b>DEPOSIT AMOUNT SELECTED</b>\n"
            "━━━━━━━━━━━━━━━━━━━━\n\n"
            f"💰 Amount: ₹{amount}\n\n"
            "📢 UPI payment system coming soon.\n"
            "Your balance will not be changed yet."
        ),
        reply_markup=back_button("balance", "⬅️ BACK"),
        parse_mode="HTML"
    )


# ==========================================
# OTHER MAIN MENU BUTTONS
# ==========================================

@dp.callback_query(F.data.in_(["redeem", "support"]))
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
