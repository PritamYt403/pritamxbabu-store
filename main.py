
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

# ==========================================
# PRITAM X BABU STORE
# VERSION 1.1 - THEMED MENU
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
                text="🔵 🛒 Product Store",
                callback_data="menu_shop"
            )
        ],
        [
            InlineKeyboardButton(
                text="🟡 💰 Add Balance",
                callback_data="menu_balance"
            ),
            InlineKeyboardButton(
                text="🟢 📦 Setup + File",
                callback_data="menu_setup"
            )
        ],
        [
            InlineKeyboardButton(
                text="🔵 👤 My Profile + Key History",
                callback_data="menu_profile"
            )
        ],
        [
            InlineKeyboardButton(
                text="🔴 🎟️ Redeem Code",
                callback_data="menu_redeem"
            ),
            InlineKeyboardButton(
                text="🟢 🆘 Support",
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
                text="🔴 ⬅️ Back to Main Menu",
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
        "🟨 <b>PRITAM X BABU STORE</b> 🟨\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"👋 <b>WELCOME, {first_name.upper()}!</b>\n\n"
        "🛍️ <b>YOUR DIGITAL STORE</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "🔵 Explore our premium products.\n"
        "🟡 Manage your store balance.\n"
        "🟢 Get setup and file information.\n"
        "🔴 Redeem your special codes.\n"
        "🆘 Contact our support team.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "⚡ <b>FAST • SIMPLE • RELIABLE</b>\n\n"
        "👇 <b>SELECT AN OPTION BELOW</b>"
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

@dp.callback_query(F.data == "menu_support")
async def support_handler(callback: CallbackQuery):

    support_text = (
        "🟢 <b>CUSTOMER SUPPORT</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "👋 <b>HELLO! NEED HELP?</b>\n\n"
        "If you face any problems with our store, "
        "products, payments or orders, feel free "
        "to contact our support team.\n\n"
        "💬 <b>DM US ANYTIME:</b>\n\n"
        "👨‍💻 @BabuGamerXSeller\n"
        "👨‍💻 @PritamTown\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💚 We are always happy to help you!\n\n"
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
                    text="🔴 ⬅️ Back to Main Menu",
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
# OTHER MENU SECTIONS
# ==========================================

@dp.callback_query(F.data.startswith("menu_"))
async def menu_handler(callback: CallbackQuery):

    responses = {

        "menu_shop": (
            "🔵 <b>PRODUCT STORE</b>\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            "🛒 Welcome to our Product Store!\n\n"
            "Explore our upcoming premium digital "
            "products and offers.\n\n"
            "⚡ Product catalog will be available soon.\n\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "💙 THANK YOU FOR VISITING!"
        ),

        "menu_balance": (
            "🟡 <b>ADD BALANCE</b>\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            "💰 Manage your store balance here.\n\n"
            "Your balance and transaction details "
            "will appear in this section.\n\n"
            "⚡ Balance system will be available soon.\n\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "💛 THANK YOU!"
        ),

        "menu_setup": (
            "🟢 <b>SETUP + FILE</b>\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            "📦 Welcome to Setup + File section.\n\n"
            "Here you will find product setup guides "
            "and related files.\n\n"
            "⚡ Setup resources will be available soon.\n\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "💚 STAY UPDATED!"
        ),

        "menu_profile": (
            "🔵 <b>MY PROFILE</b>\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            "👤 Your personal store profile.\n\n"
            "📦 Your purchase history\n"
            "🔑 Your key history\n"
            "💰 Your account balance\n\n"
            "⚡ Profile system will be available soon.\n\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "💙 YOUR ACCOUNT, YOUR STORE!"
        ),

        "menu_redeem": (
            "🔴 <b>REDEEM CODE</b>\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            "🎟️ Have a redeem code?\n\n"
            "Soon you will be able to enter your "
            "code and claim your available rewards.\n\n"
            "⚡ Redeem system will be available soon.\n\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "❤️ GOOD LUCK!"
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


# ==========================================
# MAIN
# ==========================================

async def main():

    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is missing!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
