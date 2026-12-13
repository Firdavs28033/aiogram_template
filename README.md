# Aiogram template — Wikibot

Aiogram 2 asosidagi Telegram bot shabloni. Bot o‘zbekcha Wikipedia maqolalaridan qisqacha ma’lumot qidiradi; `/start` va `/help` buyruqlari mavjud.

## Sozlash

1. Loyihani yuklab oling:

   ```sh
   git clone https://github.com/Firdavs28033/aiogram_template.git
   cd aiogram_template
   ```

2. Alohida virtual muhit yarating. Repozitoriydagi tayyor `venv/` boshqa kompyuter uchun yaratilgan bo‘lishi mumkin; undan foydalanmang.

   ```sh
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   Linux / macOS:

   ```sh
   source .venv/bin/activate
   ```

3. Bog‘liqliklarni o‘rnating:

   ```sh
   python -m pip install -r requirements.txt
   ```

   Bu eski Aiogram 2 loyihasi. Paket versiyalari o‘zaro yoki yangi Python versiyalari bilan mos kelmasligi mumkin. O‘rnatish xatosi chiqsa, pip ko‘rsatgan konfliktni tekshiring; Aiogram 3 ni shunchaki almashtirib o‘rnatish yetarli emas, kodni ham moslashtirish kerak.

4. `.env.example` faylidan mahalliy `.env` yarating va o‘zingizning qiymatlaringizni kiriting. Mavjud `.env` bo‘lsa, uni avval tekshiring.

   | O‘zgaruvchi | Qiymat |
   | --- | --- |
   | `BOT_TOKEN` | Telegram BotFather bergan bot tokeni |
   | `ADMINS` | Vergul bilan ajratilgan Telegram foydalanuvchi ID’lari |
   | `ip` | Xost IP manzili; lokal misol: `127.0.0.1` |

   `ip` nomi kichik harflarda yoziladi: `data/config.py` aynan shu kalitni o‘qiydi.

5. Loyiha ildizidan botni ishga tushiring:

   ```sh
   python app.py
   ```

   Bot ishlashi uchun internet va haqiqiy token kerak. Telegram’da botga `/start`, `/help`, keyin esa qidiriladigan mavzuni yuboring. To‘xtatish: `Ctrl+C`.

## Tuzilma

- `app.py` — polling va ishga tushish amallari.
- `loader.py` — bot, dispatcher va xotiradagi FSM storage.
- `data/config.py` — muhit o‘zgaruvchilarini o‘qish.
- `handlers/users/` — buyruqlar va Wikipedia qidiruvi.
- `middlewares/`, `filters/` — middleware va filtrlar.
- `keyboards/`, `states/`, `utils/` — yordamchi modullar.

## Tokenlarni saqlash

Haqiqiy tokenni README, issue yoki pull request ichiga yozmang. Bu repozitoriyda `.env` allaqachon kuzatuvga olingan: uni tahrirlab commit qilish qiymatlarni GitHub’ga yuboradi. Tokenni faqat mahalliy saqlang. Agar haqiqiy token ilgari ommaga chiqqan bo‘lsa, uni BotFather orqali yangilang; faylni o‘chirish eski commitlardan tokenni olib tashlamaydi.
