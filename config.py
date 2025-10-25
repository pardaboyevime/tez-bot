import os
from dotenv import load_dotenv
from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton
)

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMINS = list(map(int, os.getenv("ADMINS", "").split()))

# Asosiy menyu
MAIN_MENU = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Linebet APK ✅"), KeyboardButton(text="📱 IPhone App📱")],
        [KeyboardButton(text="🎁 Bonus 400$ 🎁"), KeyboardButton(text="📥 APK")],
    ],
    resize_keyboard=True
)

# Har bir tugma uchun ma'lumotlar
OPTIONS = [
    {
        "button": "Linebet APK ✅",
        "type": "document",
        "file_id": "BQACAgIAAxkBAAIBL2j7vSaWlukoQk9PGrkHtL60CWWmAAIVhQACR7DZS3tdBs_dIn6bNgQ",	
	"gdrive_file": "https://drive.google.com/uc?export=download&id=1EajXPb4PK65gu_2oet8j9HuIFrB11KiX",
        "text": (
            "LINEBET  Dasturi\n\n"
            "📲 Eng ishonchliy Bukmeker ❗️\n\n"
            "🎁 AMIRAN01  promokod bilan ro'yhatdan o'ting va 1-depozitingiz uchun 3.800.000 gacha bonus oling.\n\n"
            "Promokod: AMIRAN01\n\n"
            "✅ Bonus: 100%🔥\n\n"
            "📲 IPHONE VERSION\n\n"
            "🎁 LINEBET COM"
        ),
        "markup": InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="📲 IPHONE APK", url="https://lb-aff.com/L?tag=d_2748731&m=22611c&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="💎 PROMAKOD (AMIRAN01)", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="🎁 BONUS 3.800$", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="🏆 PUL TIKISH", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
            ]
        ),
    },
    {
        "button": "📱 IPhone App📱",
        "type": "photo",
        "file_id": "AgACAgIAAxkBAAOOaPuiv1uBTNJsvgW08ICYrXaRcQwAAv_0MRuSNNhLqigg54uiZFUBAAMCAAN5AAM2BA",
	"img": "https://raw.githubusercontent.com/pardaboyevime/GrantIshtirokchilar/main/IMG_20251026_001827_524.jpg",
        "text": (
            "🔥 Yangi versiya 🔥\n\n"
            "📱 LINEBET mobil ilovasi iPhone uchun 📱\n\n"
            "LINEBET mobil ilovasi iPhone uchun betarafsiz tikish va o‘yin tajribasini taklif etadi.\n\n"
            "✅ Juda tez va silliq - iPhone uchun optimallashtirilgan, ilova tezkor ishlash va silliq navigatsiyani taqdim etadi.\n\n"
            "✅ Oson kirish - Uyda yoki yo'lda bo'lsangiz ham, sevimli o'yinlaringiz va tikishlaringiz bilan har doim bog'laning.\n\n"
            "✅ Maxsus xususiyatlar - Qurilmangizga to'g'ridan-to'g'ri aksiyalar va bildirishnomalarni oling, shunda hech qanday imkoniyatni o'tkazib yubormaysiz."
        ),
        "markup": InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="📲 IPHONE APK", url="https://lb-aff.com/L?tag=d_2748731&m=22611c&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="💎 PROMAKOD (AMIRAN01)", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="🎁 BONUS 3.800$", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="🏆 PUL TIKISH", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
            ]
        ),
    },
    {
        "button": "🎁 Bonus 400$ 🎁",
        "type": "photo",
        "file_id": "AgACAgIAAxkBAAOOaPuiv1uBTNJsvgW08ICYrXaRcQwAAv_0MRuSNNhLqigg54uiZFUBAAMCAAN5AAM2BA",
	"img": "https://raw.githubusercontent.com/pardaboyevime/GrantIshtirokchilar/main/IMG_20251026_001819_956.jpg",
        "text": (
            "🔥 50 000 ➝ 175 000 🔥\n\n"
            "🎁 100 000 ➝ 240 000 🎁\n\n"
            "Qanday ishlaydi ❓\n\n"
            "1⃣ Promokodim orqali LINEBET dan ro‘yxatdan o‘tasiz\n\n"
            "🔴 Promakod AMIRAN01\n\n"
            "2⃣ Hisobingizni 50 000 so‘m bilan to‘ldirasiz 💸\n\n"
            "3⃣ Balansingizda darhol 175 000 so‘m paydo bo‘ladi! 💸\n\n"
            "✅ Hammasi avtomatik\n✅ Faqat yangi foydalanuvchilar uchun\n✅ Ishonchli va tezkor"
        ),
        "markup": InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="🏆 PUL TIKISH", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="💎 PROMAKOD (AMIRAN01)", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="💎 PRANAKOD AMIRAN01 🏦", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="💻 LINEBET APK 📲", url="https://t.me/AMIRAN_PROMA")],
            ]
        ),
    },
    {
        "button": "📥 APK",
        "type": "document",
        "gdrive_file": "https://drive.google.com/uc?export=download&id=1EajXPb4PK65gu_2oet8j9HuIFrB11KiX",
        "text": (
            "LINEBET  Dasturi\n\n"
            "📲 Eng ishonchliy Bukmeker ❗️\n\n"
            "🎁 AMIRAN01  promokod bilan ro'yhatdan o'ting va 1-depozitingiz uchun 3.800.000 gacha bonus oling.\n\n"
            "Promokod: AMIRAN01\n\n"
            "✅ Bonus: 100%🔥\n\n"
            "📲 IPHONE VERSION\n\n"
            "🎁 LINEBET COM"
        ),
        "markup": InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="📲 IPHONE APK", url="https://lb-aff.com/L?tag=d_2748731&m=22611c&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="💎 PROMAKOD (AMIRAN01)", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="🎁 BONUS 3.800$", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
                [InlineKeyboardButton(text="🏆 PUL TIKISH", url="https://lb-aff.com/L?tag=d_2748731m_22611c_site&site=2748731&ad=22611&r=registration")],
            ]
        ),
    },
]
