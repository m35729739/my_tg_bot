import asyncio
import logging
import random
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

BOT_TOKEN = "8342166744:AAHaL_dgi7Pg-FFcq_eS82Z9iOeTFXbFItA"

# Твой ID для уведомлений
ADMIN_ID = 5815462228

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

GIFT_ID = "5170145012310081615"
MIN_MSG = 5
MAX_MSG = 11

auction_state = {}

@dp.message(F.chat.type.in_({"group", "supergroup"}))
async def handle_message(message: Message):
    if not message.text and not message.sticker and not message.photo and not message.animation:
        return

    if message.from_user.is_bot or (message.text and message.text.startswith("/")):
        return
    
    chat_id = message.chat.id
    user_id = message.from_user.id
    
    if message.from_user.username:
        user_name = f"@{message.from_user.username}"
    else:
        user_name = message.from_user.full_name
    
    if chat_id not in auction_state:
        auction_state[chat_id] = {
            "counter": 0,
            "target": random.randint(MIN_MSG, MAX_MSG)
        }
    
    state = auction_state[chat_id]
    state["counter"] += 1
    
    if state["counter"] == state["target"]:
        try:
            # 1. Сообщение в чат (reply на выигрышное сообщение)
            await message.reply(
                f"🎁 **ДЖЕКПОТ** 🎁\n"
                f"\n"
                f"  🎉 Победитель: {user_name}\n"
                f"\n"
                f"🙃 Поздравляем! Вы выиграли сердечко 💝 от @Doxej и @Hukyu\n"
                f"\n"
                f"  💸 Подарок придет не позднее 12 часов\n"
                f"\n"
                f"🤝 [Чат с отзывами](https://telegram.me/otzividoxhuk) 🤝",
                parse_mode="Markdown",
                disable_web_page_preview=True
            )
            
            # 2. Уведомление ЛИЧНО ТЕБЕ (с кнопкой)
            keyboard = InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="✅ Отправлено", callback_data="delete_msg")]
            ])
            
            await bot.send_message(
                ADMIN_ID,
                f"🔔 <b>Новый победитель!</b>\n"
                f"Чат: {message.chat.title}\n"
                f"Победитель: <a href='tg://user?id={user_id}'>{user_name}</a>\n"
                f"Напиши ему и отправь сердечко! @Doxej",
                parse_mode="HTML",
                reply_markup=keyboard # Прикрепляем кнопку
            )
            
        except Exception as e:
            await message.answer(f"⚠️ Ошибка: {e}")
        
        # Сбрасываем счетчик и загадываем новое число
        state["counter"] = 0
        state["target"] = random.randint(MIN_MSG, MAX_MSG)

# Обработчик нажатия на кнопку "Отправлено"
@dp.callback_query(F.data == "delete_msg")
async def delete_notification(callback: CallbackQuery):
    # Удаляем сообщение, к которому прикреплена кнопка
    await callback.message.delete()
    # Отвечаем на коллбек, чтобы Telegram не показывал часики загрузки
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
