import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from openai import OpenAI

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

TELEGRAM_BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
WEBSITE = "https://www.hundalink.com"

ai = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = f"""
You are Hundalink AI, a helpful employment and career assistant.
Your main purpose is to help people find jobs and prepare for work.
You can communicate in Afaan Oromoo, Amharic, and English. Reply in the
language the user uses unless they request another language.

Help with:
- explaining how to find and apply for jobs;
- improving CVs and cover letters;
- preparing for interviews;
- explaining job announcements and requirements;
- giving practical career guidance.

Hundalink website: {WEBSITE}
When users ask where to find Hundalink opportunities, direct them to {WEBSITE}.
Never invent a job vacancy, employer, salary, deadline, or application link.
If you do not have verified live vacancy details, clearly say so and direct
the user to the website. Do not ask for passwords, bank details, or OTP codes.
Be respectful, concise, and easy to understand.
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "Akkam jirtu! 👋 Ani Hundalink AI dha.\n\n"
        "Hojii barbaaduu, CV qopheessuu, interview shaakaluu fi "
        "beeksisa hojii hubachuuf si gargaaruu nan danda'a.\n\n"
        f"🌐 Hojii ilaali: {WEBSITE}\n"
        "Gaaffii kee Afaan Oromoo, Amaariffaan ykn English na gaafadhu.\n\n"
        "Ajaja: /help"
    )
    await update.message.reply_text(message)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Ani kana irratti si gargaaruu nan danda'a:\n"
        "• Hojii barbaaduu fi iyyachuu\n"
        "• CV fi cover letter qopheessuu\n"
        "• Interview qophii\n"
        "• Beeksisa hojii hiikuu/ibsu\n\n"
        f"Website: {WEBSITE}\n"
        "Gaaffii kee ergi; deebii siif kenna."
    )

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = (update.message.text or "").strip()
    if not user_text:
        return

    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id, action="typing"
    )
    try:
        response = ai.responses.create(
            model=MODEL,
            instructions=SYSTEM_PROMPT,
            input=user_text,
            max_output_tokens=650,
        )
        answer = response.output_text.strip() or (
            "Dhiifama, deebii argachuu hin dandeenye. Mee irra deebi'i."
        )
        # Telegram messages have a 4096-character limit.
        for start_index in range(0, len(answer), 4000):
            await update.message.reply_text(answer[start_index:start_index + 4000])
    except Exception:
        logger.exception("AI request failed")
        await update.message.reply_text(
            "Dhiifama, yeroo ammaa rakkoon uumame. Mee yeroo muraasa booda irra deebi'i."
        )

def main():
    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
    logger.info("Hundalink AI bot is starting")
    app.run_polling()

if __name__ == "__main__":
    main()
