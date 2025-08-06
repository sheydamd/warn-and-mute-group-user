import asyncio
import json
import os
import nest_asyncio
from datetime import datetime, timedelta
from telegram import ChatPermissions, Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

TOKEN = "your-token"
WARNINGS_FILE = "warnings.json"
BANNED_WORDS_FILE = "a.txt"

def load_banned_words():
    if not os.path.exists(BANNED_WORDS_FILE):
        return []
    with open(BANNED_WORDS_FILE, "r", encoding="utf-8") as file:
        return [line.strip().lower() for line in file.readlines() if line.strip()]

def load_warnings():
    if not os.path.exists(WARNINGS_FILE):
        return {}
    with open(WARNINGS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_warnings(data):
    try:
        with open(WARNINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"⚠️ خطا در ذخیره هشدارها: {e}")

async def mute_user(context: ContextTypes.DEFAULT_TYPE, chat_id: int, user_id: int):
    try:
        await context.bot.restrict_chat_member(
            chat_id=chat_id,
            user_id=user_id,
            permissions=ChatPermissions(can_send_messages=False),
            until_date=datetime.utcnow() + timedelta(minutes=5),
        )
    except Exception as e:
        print(f"⚠️ خطا در سکوت کردن کاربر: {e}")

async def unmute_user_after_delay(context, chat_id, user_id, delay_minutes):
    await asyncio.sleep(delay_minutes * 60)
    try:
        await context.bot.restrict_chat_member(
            chat_id=chat_id,
            user_id=user_id,
            permissions=ChatPermissions(can_send_messages=True),
        )
        print(f"✅ سکوت کاربر {user_id} برداشته شد.")
    except Exception as e:
        print(f"⚠️ خطا در برداشتن سکوت کاربر: {e}")

async def check_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.type not in ["group", "supergroup"]:
        return

    message_text = update.message.text.lower()
    banned_words = load_banned_words()
    user = update.effective_user
    chat_id = str(update.effective_chat.id)
    user_id = str(user.id)
    key = f"{chat_id}_{user_id}"
    warnings_data = load_warnings()

    if any(bad_word in message_text for bad_word in banned_words):
        warning_info = warnings_data.get(key, {"name": user.first_name, "count": 0, "timestamps": []})

        # به‌روزرسانی نام کاربر (مفید است اگر نام تغییر کرده باشد)
        warning_info["name"] = user.first_name

        # افزایش هشدار و ذخیره زمان
        warning_info["count"] += 1
        warning_info["timestamps"].append(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        warnings_data[key] = warning_info
        save_warnings(warnings_data)

        if warning_info["count"] < 3:
            await update.message.reply_text(
                f"⚠️ هشدار برای {user.first_name}\n\n"
                f"پیام شما شامل کلمات ممنوعه بود.\n"
                f"<b>هشدار {warning_info['count']} از ۳</b>",
                parse_mode="HTML"
            )
        else:
            await update.message.reply_text(
                f"🚫 @{user.first_name}، شما ۳ هشدار دریافت کردید و اکنون به مدت ۵ دقیقه سایلنت شدید.",
                parse_mode="HTML"
            )
            await mute_user(context, int(chat_id), int(user_id))

            # ریست هشدار با حفظ نام کاربر
            warnings_data[key] = {
                "name": user.first_name,
                "count": 0,
                "timestamps": []
            }
            save_warnings(warnings_data)

            asyncio.create_task(unmute_user_after_delay(context, int(chat_id), int(user_id), 5))

            asyncio.create_task(unmute_user_after_delay(context, int(chat_id), int(user_id), 5))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام! من آماده‌ام.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("کلمات ممنوعه نفرست :)")

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_message))

    print("✅ ربات در حال اجراست...")
    await app.run_polling()

if __name__ == "__main__":
    nest_asyncio.apply()
    asyncio.get_event_loop().run_until_complete(main())