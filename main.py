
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
# ==================================

BOT_TOKEN = os.getenv("BOT_TOKEN")
SUPPORT_USERNAME = os.getenv("SUPPORT_USERNAME", "")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ==================================
# MAIN MENU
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
# BACK BUTTON
# ==================================

back_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⬅️ Back to Main Menu",
                callback_data="menu_home"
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
# SUPPORT BUTTON
# ==================================


# ==================================
# CUSTOMER SUPPORT
# ==================================

@dp.callback_query(F.data == "menu_support")
async def support_handler(callback: CallbackQuery):

    support_text = (
        "🆘 <b>CUSTOMER SUPPORT</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "👋 <b>Hello! Need Help?</b>\n\n"
        "If you face any problems with our store, "
        "products, payments or orders, feel free "
        "to contact our support team.\n\n"
        "💬 <b>DM us anytime:</b>\n\n"
        "👨‍💻 @BabuGamerXSeller\n"
        "👨‍💻 @PritamTown\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💛 We are always happy to help you!\n\n"
        "🙏 Thank you for choosing "
        "<b>PRITAM X BABU STORE</b>."
    )

    support_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="👨‍💻 Contact Support 1",
                    url="https://t.me/BabuGamerXSeller"
                )
            ],
            [
                InlineKeyboardButton(
                    text="👨‍💻 Contact Support 2",
                    url="https://t.me/PritamTown"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ Back to Main Menu",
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

# ==================================
# BACK TO MAIN MENU
# ==================================

@dp.callback_query(F.data == "menu_home")
async def back_to_home(callback: CallbackQuery):

    first_name = callback.from_user.first_name or "User"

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

    await callback.answer()

    await callback.message.edit_text(
        welcome_text,
        reply_markup=main_keyboard,
        parse_mode="HTML"
    )


# ==================================
# OTHER MENU BUTTONS
# ==================================

@dp.callback_query(F.data.startswith("menu_"))
async def menu_handler(callback: CallbackQuery):

    responses = {
        "menu_shop": (
            "🛒 <b>PRODUCT STORE</b>\n\n"
            "Our product catalog is coming soon! 🚀"
        ),
        "menu_balance": (
            "💰 <b>ADD BALANCE</b>\n\n"
            "Balance feature is coming soon! 🚀"
        ),
        "menu_setup": (
            "📦 <b>SETUP + FILE</b>\n\n"
            "Setup and file section is coming soon! 🚀"
        ),
        "menu_profile": (
            "👤 <b>MY PROFILE + KEY HISTORY</b>\n\n"
            "Profile feature is coming soon! 🚀"
        ),
        "menu_redeem": (
            "🎟️ <b>REDEEM CODE</b>\n\n"
            "Redeem feature is coming soon! 🚀"
        ),
    }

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


# ==================================
# MAIN
# ==================================

async def main():

    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is missing!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
