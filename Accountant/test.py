from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import WebAppInfo

bot = Bot('8885397650:AAGKP5wBoZ4cEKhkhu_XDznv_aG6De5bPXA')
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton('Открыть веб страницу', web_app=WebAppInfo(url='https://google.com/index.html')))
    await message.answer('Привет! Нажми на кнопку ниже, чтобы открыть веб страницу.', reply_markup=markup)
    

executor.start_polling(dp)