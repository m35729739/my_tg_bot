import asyncio
import logging
import random
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

BOT_TOKEN = "8342166744:AAHaL_dgi7Pg-FFcq_eS82Z9iOeTFXbFItA"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

GIFT_ID = "5170145012310081615"
MIN_MSG = 4
MAX_MSG = 15

auction_state = {}

@dp.message(F.chat.type.in_({"group", "supergroup"}))
async def handle_message(message: Message):
    # Игнорируем ботов и команды
    if message.from_user.is_bot or (message.text and message.text.startswith("/")):
        return
    
    # Игнорируем системные сообщения (вход/выход, без текста)
    if not message.text:
        return
    
    chat_id = message.chat.id
    user_id = message.from_user.id
    user_name = message.from_user.full_name
    
    if chat_id not in auction_state:
        auction_state[chat_id] = {
            "counter": 0,
            "target": random.randint(MIN_MSG, MAX_MSG)
        }
    
    state = auction_state[chat_id]
    state["counter"] += 1
    
    # Строгое равенство, чтобы выпадало ровно на загаданном числе
    if state["counter"] == state["target"]:
        try:
            await message.reply(
                f"🎁 **ДЖЕКПОТ** 🎁\n"
                f"\n"
                f"  🎉 Победитель: {user_name}\n"
                f"\n"
                f"🙃 Поздравляем! Вы выиграли сердечко 💝 от @Doxej и @Hukyu\n"
                f"\n"
                f"  💸 Подарок придет не позднее 2 часов\n"
                f"\n"
                f"🤝 [Чат с отзывами](https://telegram.me/otzividoxhuk) 🤝",
                parse_mode="Markdown",
                disable_web_page_preview=True
            )
        except Exception as e:
            await message.answer(f"⚠️ Ошибка: {e}")
        
        # Сбрасываем счетчик и загадываем новое число
        state["counter"] = 0
        state["target"] = random.randint(MIN_MSG, MAX_MSG)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
