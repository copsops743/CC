import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

# ===== ТВОИ ДАННЫЕ =====
BOT_TOKEN = "8797991386:AAEo-fimvtVUV7x8uP-UcJFaydtCE35xFos"
CIPHERCHAT_BOT_LINK = "http://t.me/OfficialCipherChat_bot/open"

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# ===== ФУНКЦИИ БОТА =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Приветственное сообщение с кнопками"""
    keyboard = [
        [InlineKeyboardButton("🚀 Перейти в CipherChats", url=CIPHERCHAT_BOT_LINK)],
        [InlineKeyboardButton("📄 Политика конфиденциальности", callback_data="privacy")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "👋 Привет! Я CipherChats бот - безопасный мессенджер\n\n"
        "Канал: https://t.me/Official_CipherChats",
        reply_markup=reply_markup
    )


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка нажатий на кнопки"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "privacy":
        privacy_text = """📄 *Политика конфиденциальности CipherChats*

🔐 *Что мы собираем:*
• Telegram ID
• Ваше имя из Telegram
• Дату регистрации

🚫 *Что мы НЕ собираем:*
• Номер телефона
• Email
• Геолокацию
• Контакты
• Пароли

🔒 *Безопасность:*
• Все сообщения зашифрованы
• Мы НЕ можем прочитать ваши переписки
• Данные хранятся не более 30 дней

📤 *Передача данных:*
Мы НЕ передаём ваши данные рекламным сетям, маркетинговым компаниям или третьим лицам.

⚡ *Ваши права:*
• Запросить свои данные
• Удалить аккаунт
• Отозвать согласие

_Используя CipherChats, вы соглашаетесь с данной политикой._"""

        keyboard = [[InlineKeyboardButton("🔙 Назад", callback_data="back_to_menu")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            privacy_text,
            parse_mode="Markdown",
            reply_markup=reply_markup
        )
    
    elif query.data == "back_to_menu":
        keyboard = [
            [InlineKeyboardButton("🚀 Перейти в CipherChats", url=CIPHERCHAT_BOT_LINK)],
            [InlineKeyboardButton("📄 Политика конфиденциальности", callback_data="privacy")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            "👋 Привет! Я CipherChats бот - безопасный мессенджер\n\n"
            "Канал: https://t.me/Official_CipherChats",
            reply_markup=reply_markup
        )


# ===== ЗАПУСК БОТА =====
def main():
    # Создаем приложение
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Команды
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_callback))
    
    # Запускаем бота
    application.run_polling()


if __name__ == '__main__':
    main()