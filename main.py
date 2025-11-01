import json
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, ContentType


# токен бота
def create_bot(config_file='token.json'):
    with open(config_file, 'r') as file:
        config = json.load(file)

    return Bot(token=config['bot_token'])


# создаем объекты бота и диспетчера
bot = create_bot()
dp = Dispatcher()


# обрабатываем команду \start
@dp.message(Command(commands=["start"]))
async def process_start_command(message: Message):
    await message.answer(f"Привет!\nМеня зовут Мяу Бот\nДавай начнем, напиши мне что-нибудь")

# обрабатываем команду \help
@dp.message(Command(commands=["help"]))
async def process_help_command(message: Message):
    await message.answer(f"Напиши мне любую цифру и в ответ\nя пришлю тебе 'мяу' столько раз\nсколько ты написал")

# если пользователь пришлет фотографию, бот отправит ее ему
@dp.message(F.photo)
async def send_photo(message: Message):
    await message.reply_photo(message.photo[0].file_id)

# обрабатываем команду ввода текста пользователя
@dp.message()
async def send_meow(message: Message):
    user_text = message.text
    number = None
    if user_text.isdigit():
        number = int(user_text)

        final_message = "МЯУ " * number
        await message.answer(final_message)
    else:
        await message.answer(f"Напиши мне любую цифру и в ответ\nя пришлю тебе 'мяу' столько раз\nсколько ты написал")

if __name__ == '__main__':
    dp.run_polling(bot)