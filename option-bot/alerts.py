import requests
import pandas as pd
import logging
from test.credentials import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
from test.fetch_data import symbol
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CommandHandler, CallbackQueryHandler, CallbackContext, Application

'''# Configure logging
logging.basicConfig(level=logging.INFO)

def send_telegram_message(message: str) -> None:
    """Send a message to the Telegram bot."""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": message}
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()  # Raise an error for bad responses
        logging.info(f"Telegram notification sent: {message}")
    except requests.RequestException as e:
        logging.error(f"Failed to send Telegram message: {e}")

def send_signal(image_path: str, caption: str) -> None:
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendPhoto"
    
    try:
        with open(image_path, 'rb') as image_file:
            payload = {"chat_id": TELEGRAM_CHAT_ID, "caption": caption}
            files = {"photo": image_file}
            response = requests.post(url, data=payload, files=files)
            response.raise_for_status()  # Raise an error for bad responses
            logging.info("Image sent successfully!")
    except FileNotFoundError:
        logging.error(f"Error: Image file not found at {image_path}")
    except requests.RequestException as e:
        logging.error(f"Error sending image: {e}")

sent_signals = set()  # To keep track of sent messages

# alerts.py
def notify_dominant_signal(row: pd.Series, bullish_columns: list, bearish_columns: list) -> None:
    bullish_signals = [col for col in bullish_columns if row[col] is True]
    bearish_signals = [col for col in bearish_columns if row[col] is True]

    if len(bullish_signals) > len(bearish_signals):
        message = (
            "🤖 : 📈 Bullish Signal Detected!\n"
            f"Time: {row.name}\n"  # Use row.name to get the index (timestamp)
            f"Indicators: {', '.join(bullish_signals)}\n"
            f"Total Bullish Indicators: {len(bullish_signals)}"
        )
        send_signal('DAIO/static/images/2.png', message)
    elif len(bullish_signals) < len(bearish_signals):
        message = (
            "🤖 : 📉 Bearish Signal Detected!\n"
            f"Time: {row.name}\n"
            f"Indicators: {', '.join(bearish_signals)}\n"
            f"Total Bearish Indicators: {len(bearish_signals)}"
        )
        send_signal('DAIO/static/images/1.png', message)
    else:
        message = (
            "🤖 : 🔍 Neutral Signal Detected!\n"
            f"Time: {row.name}\n"
            f"Bullish Indicators: {len(bullish_signals)}\n"
            f"Bearish Indicators: {len(bearish_signals)}"
        )
'''


async def start(update: Update, context: CallbackContext) -> None:
    """Sends a message with inline buttons attached."""
    keyboard = [
        [InlineKeyboardButton("Option 1", callback_data='1')],
        [InlineKeyboardButton("Option 2", callback_data='2')],
        [InlineKeyboardButton("Option 3", callback_data='3')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text('Please choose an option:', reply_markup=reply_markup)

async def button_callback(update: Update, context: CallbackContext) -> None:
    """Parses the CallbackQuery and updates the message text."""
    query = update.callback_query
    await query.answer()  # Acknowledge the callback
    await query.edit_message_text(text=f"You selected option: {query.data}")

def main() -> None:
    """Run the bot."""
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CallbackQueryHandler(button_callback))
    application.run_polling()

if __name__ == '__main__':
    main()    

   