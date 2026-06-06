import asyncio
import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# ========== НАСТРОЙКИ ==========
BOT_TOKEN = "8810391685:AAEUtDStDfi7P-VgJeKWlLo4GZmm3-0SIXo"  # Получи у @BotFather
CHANNEL_USERNAME = "@cadcas"  # или числовой ID: -1001234567890
CHANNEL_INVITE_LINK = "https://t.me/+uAylJabdljwyOWVi"
VPN_KEY = "https://maloy.duckdns.org/sub/TWF0dmV5X2ZyaWVuZF8yLDE3Nzc0NTIyMzUxW0vSCkGyP"
# ================================

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def get_check_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📢 Подписаться на канал", url=CHANNEL_INVITE_LINK)],
        [InlineKeyboardButton(text="✅ Я подписался — выдай ключ", callback_data="check_sub")]
    ])


async def is_subscribed(user_id: int) -> bool:
    try:
        member = await bot.get_chat_member(chat_id=CHANNEL_USERNAME, user_id=user_id)
        return member.status in ("member", "administrator", "creator")
    except Exception as e:
        logging.warning(f"Ошибка проверки подписки: {e}")
        return False


@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer(
        "🔐 <b>Бесплатный VPN-ключ</b>\n\n"
        "Чтобы получить ключ от VPN — подпишись на наш канал.\n\n"
        "После подписки нажми кнопку <b>«Я подписался»</b> 👇",
        reply_markup=get_check_keyboard(),
        parse_mode="HTML"
    )


@dp.callback_query(F.data == "check_sub")
async def check_subscription(callback: types.CallbackQuery):
    user_id = callback.from_user.id

    if await is_subscribed(user_id):
        await callback.message.edit_text(
            "✅ <b>Подписка подтверждена!</b>\n\n"
            "🔑 Твой VPN-ключ:\n\n"
            f"<code>{VPN_KEY}</code>\n\n"
            "Скопируй ключ и вставь в приложение.",
            parse_mode="HTML"
        )
    else:
        await callback.answer(
            "❌ Ты ещё не подписан на канал! Подпишись и попробуй снова.",
            show_alert=True
        )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())