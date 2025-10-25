from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📸 Rasm 1"), KeyboardButton(text="📸 Rasm 2")],
            [KeyboardButton(text="📱 APK Fayl"), KeyboardButton(text="ℹ️ Ma’lumot"), KeyboardButton(text="🖼️ Banner")],
        ],
        resize_keyboard=True
    )
