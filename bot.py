
import os
import random

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎮 Гирифтани сигнал", callback_data="signal")],
        [InlineKeyboardButton("📋 Таърихи сигналҳо", callback_data="history")],
    ]

    await update.message.reply_text(
        "🐔 Хуш омадӣ ба Chicken Road!\n\n"
        "Барои гирифтани сигнали намоишӣ тугмаро пахш кун.",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "signal":
        steps = random.choice([2, 3, 4, 5, 6, 7])
        history = context.user_data.setdefault("history", [])
        history.append(steps)

        keyboard = [
            [InlineKeyboardButton("🔄 Сигнали нав", callback_data="signal")],
            [InlineKeyboardButton("📋 Таърихи сигналҳо", callback_data="history")],
        ]

        await query.edit_message_text(
            f"🐔 Chicken Road\n\n"
            f"🎯 Қадамҳои намоишӣ: {steps}\n\n"
            "⚠️ Ин рақам тасодуфӣ аст ва натиҷаи бозии воқеиро пешгӯӣ намекунад.",
            reply_markup=InlineKeyboardMarkup(keyboard),
        )

    elif query.data == "history":
        history = context.user_data.get("history", [])

        if history:
            result = "\n".join(
                f"{i + 1}. {steps} қадам"
                for i, steps in enumerate(history[-10:])
            )
        else:
            result = "Ҳоло таърихи сигналҳо нест."

        keyboard = [
            [InlineKeyboardButton("🎮 Гирифтани сигнал", callback_data="signal")]
        ]

        await query.edit_message_text(
            f"📋 Таърихи сигналҳо:\n\n{result}",
            reply_markup=InlineKeyboardMarkup(keyboard),
        )


def main():
    token = os.environ.get("BOT_TOKEN")
    secret = os.environ.get("WEBHOOK_SECRET")
    render_url = os.environ.get("RENDER_EXTERNAL_URL")
    port = int(os.environ.get("PORT", "10000"))

    if not token or not secret or not render_url:
        print("Missing environment variables")
        return

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("Starting Chicken Road bot...")

    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path=secret,
        webhook_url=f"{render_url.rstrip('/')}/{secret}",
        secret_token=secret,
    )


if __name__ == "__main__":
    main()
