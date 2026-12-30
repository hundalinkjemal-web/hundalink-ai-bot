# Hundalink AI Telegram Bot

A Telegram career assistant for Hundalink. It supports Afaan Oromoo, Amharic,
and English, and can help with CVs, applications, interviews, and understanding
job announcements.

## 1. Create the Telegram bot
1. Open Telegram and chat with **@BotFather**.
2. Send `/newbot` and follow the instructions.
3. Copy the bot token. Keep it private.

## 2. Get an OpenAI API key
Create an API key in the OpenAI developer platform. API usage may incur
separate charges. Keep the key private.

## 3. Deploy on Render
1. Upload these project files to the GitHub repository `hundalink-ai-bot`.
2. In Render, choose **New + → Blueprint** and connect that repository,
   or create a **Background Worker** from the repository.
3. Add these environment variables in Render:
   - `TELEGRAM_BOT_TOKEN`
   - `OPENAI_API_KEY`
   - `OPENAI_MODEL` = `gpt-4.1-mini`
4. Deploy. The worker runs `python bot.py`.

## Important security notes
- Never upload `.env` files or paste bot/API tokens into GitHub, Telegram groups,
  screenshots, or public chats.
- If a token is exposed, revoke it and create a new one.
- The bot does not claim to have live vacancy data. It directs users to
  https://www.hundalink.com so they can verify current listings.
