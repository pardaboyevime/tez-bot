from aiogram import Router, types
from aiogram.filters import CommandStart
from aiogram.types import FSInputFile, URLInputFile
from config import OPTIONS, MAIN_MENU
import aiohttp
import os

router = Router()

@router.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer(
        (
            "LINEBET  Dasturi\n\n"
            "📲 Eng ishonchliy Bukmeker ❗️\n\n"
            "🎁 AMIRAN01  promokod bilan ro'yhatdan o'ting va 1-depozitingiz uchun 3.800.000 gacha bonus oling.\n\n"
            "Promokod: AMIRAN01\n\n"
            "✅ Bonus: 100%🔥\n\n"
            "📲 IPHONE VERSION\n\n"
            "🎁 LINEBET COM"
        ),
        reply_markup=MAIN_MENU
    )


@router.message()
async def option_handler(message: types.Message):
    text = message.text.strip()
    option = next((opt for opt in OPTIONS if opt["button"] == text), None)

    if not option:
        await message.answer("❌ Bunday variant topilmadi.")
        return

    # --- Dinamik tarzda javob tayyorlaymiz ---
    markup = option.get("markup")
    caption = option.get("text", "")

    # 1️⃣ Agar Google Drive fayl bo‘lsa (bot yuklab olib yuboradi)
    if "gdrive_file" in option:
        gdrive_url = option["gdrive_file"]

        async with aiohttp.ClientSession() as session:
            async with session.get(gdrive_url) as resp:
                if resp.status == 200:
                    data = await resp.read()
                    temp_path = "temp_linebet.apk"
                    with open(temp_path, "wb") as f:
                        f.write(data)
                    await message.answer_document(
                        document=FSInputFile(temp_path),
                        caption=caption,
                        reply_markup=markup
                    )
                    os.remove(temp_path)
                    return
                else:
                    await message.answer("❌ Google Drive’dan yuklab olishda xatolik yuz berdi.")
                    return

    # 2️⃣ Agar rasm bo‘lsa
    if "img" in option:
        try:
            await message.answer_photo(
                URLInputFile(option["img"]),
                caption=caption,
                reply_markup=markup
            )
            return
        except Exception as e:
            await message.answer(f"⚠️ Rasmni yuborishda xatolik: {e}")
            return

    # 3️⃣ Agar lokal fayl bo‘lsa
    if "local_file" in option:
        file_path = option["local_file"]
        if os.path.exists(file_path):
            await message.answer_document(
                FSInputFile(file_path),
                caption=caption,
                reply_markup=markup
            )
            return
        else:
            await message.answer("❌ Lokal fayl topilmadi.")
            return

    # 4️⃣ Agar faqat matn bo‘lsa
    await message.answer(caption, reply_markup=markup)
