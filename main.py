import asyncio
import logging,sys,os
from aiogram import Dispatcher,Bot,F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv
load_dotenv()
API=os.getenv("API")
dp=Dispatcher()

menu= [
    "IT Live haqida🏤",
    'Kurslar',
    'Mentorlar',
    'Murojat uchun',
    'Lokatsiya'
]

@dp.message(Command('start'))
async def start_handler(msg:Message):
    button=ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=item)] for item in menu
        ],resize_keyboard=True
    )
    await msg.answer("salom hush kelibsiz",reply_markup=button)

@dp.message(F.text.in_(menu))
async def Menu_hadler(msg:Message):
    T=msg.text
    if menu[0]==T:
        await msg.answer("""
🏤 IT Live haqida

IT Live — bu zamonaviy IT bilimlarini o‘rgatishga ixtisoslashgan o‘quv markazi. Bizning maqsadimiz — talabalarni amaliy ko‘nikmalar bilan ta’minlab, ularni IT sohasida muvaffaqiyatli karyera qilishiga yordam berish.
IT Live’da tajribali mentorlar, zamonaviy dars uslublari va real loyihalar orqali o‘qish imkoniyati mavjud.
        """)
    elif menu[3]==T:
        await msg.answer("""📞 Murojat uchun

Savollaringiz yoki ro‘yxatdan o‘tish uchun biz bilan bog‘lanishingiz mumkin:

📱 Telefon: +998 XX XXX XX XX
📩 Telegram: @itlive_support
📧 Email: info@itlive.uz

Biz sizga imkon qadar tez javob beramiz.""")
@dp.message()
async def message_handler(msg:Message):
    T=msg.text
    if T.lower()=='seni kim yaratgan'or T.lower()=='seni kim yasagan':
        await msg.answer('Asadbek')
    else:
        await msg.answer('Salom Akbarjom')


async def main():
    bot=Bot(token=API)
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
