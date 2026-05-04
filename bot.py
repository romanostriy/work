import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, ContextTypes, ConversationHandler
)

# ─── НАСТРОЙКИ ────────────────────────────────────────────────────────────────
BOT_TOKEN = "7962836028:AAFkGEZSHoNzMXztRhqmM4YLjGHtu29D7XE"
CHANNEL_LINK = "https://t.me/WebWave4"
OWNER_CHAT_ID = "1267090175"  # узнать: написать @userinfobot

# ─── ШАГИ ЗАЯВКИ ─────────────────────────────────────────────────────────────
ASK_NAME, ASK_BUSINESS, ASK_CONTACT = range(3)

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

# ─── ГЛАВНОЕ МЕНЮ ─────────────────────────────────────────────────────────────
def main_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💼 Портфолио", callback_data="portfolio"),
         InlineKeyboardButton("💰 Цены", callback_data="prices")],
        [InlineKeyboardButton("📋 Оставить заявку", callback_data="order")],
        [InlineKeyboardButton("❓ Частые вопросы", callback_data="faq"),
         InlineKeyboardButton("✍️ Написать напрямую", url="https://t.me/WebWave4")],
    ])

# ─── /start ───────────────────────────────────────────────────────────────────
async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    name = update.effective_user.first_name or "друг"
    text = (
        f"👋 Привет, {name}!\n\n"
        f"Я бот студии <b>WebWave</b> — делаем сайты для малого бизнеса под ключ.\n\n"
        f"🍽 Кафе и рестораны\n"
        f"💅 Салоны красоты и мастера\n"
        f"🛍 Магазины и услуги\n\n"
        f"<b>От $99 · Готово за 5–7 дней</b>\n\n"
        f"Выберите что вас интересует 👇"
    )
    await update.message.reply_text(text, parse_mode="HTML", reply_markup=main_keyboard())

# ─── ПОРТФОЛИО ────────────────────────────────────────────────────────────────
PORTFOLIO = [
    ("🍽 Кафе «Уют»", "Лендинг с меню, фото и картой\nРезультат: +23 клиента в первый месяц", "https://t.me/WebWave4"),
    ("💅 Салон красоты", "Сайт с портфолио мастеров и онлайн-записью\nРезультат: топ-3 Google за 2 недели", "https://t.me/WebWave4"),
    ("🛍 Магазин одежды", "Каталог товаров с формой заказа\nРезультат: +34% онлайн-заявок", "https://t.me/WebWave4"),
]

async def portfolio(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = "💼 <b>Наши работы:</b>\n\n"
    buttons = []
    for title, desc, link in PORTFOLIO:
        text += f"<b>{title}</b>\n{desc}\n\n"
        buttons.append([InlineKeyboardButton(f"Смотреть → {title}", url=link)])
    buttons.append([InlineKeyboardButton("⬅️ Назад", callback_data="back")])
    await q.edit_message_text(text, parse_mode="HTML",
                               reply_markup=InlineKeyboardMarkup(buttons))

# ─── ЦЕНЫ ─────────────────────────────────────────────────────────────────────
async def prices(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = (
        "💰 <b>Наши цены:</b>\n\n"
        "🟢 <b>Старт — $99</b>\n"
        "Сайт-визитка до 4 секций\n"
        "Дизайн + адаптив + WhatsApp кнопка\n"
        "Срок: 3–4 дня\n\n"
        "🔵 <b>Бизнес — $150</b>\n"
        "Лендинг до 6 секций\n"
        "Портфолио / меню / прайс\n"
        "Форма заявки + базовое SEO\n"
        "Срок: 5–6 дней\n\n"
        "🟣 <b>Про — $200</b>\n"
        "Многостраничный сайт\n"
        "Полное SEO + аналитика\n"
        "2 месяца поддержки бесплатно\n"
        "Срок: 7 дней\n\n"
        "✅ Все пакеты включают: хостинг на 1 месяц, обучение, правки"
    )
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("📋 Оставить заявку", callback_data="order")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="back")],
    ])
    await q.edit_message_text(text, parse_mode="HTML", reply_markup=kb)

# ─── FAQ ──────────────────────────────────────────────────────────────────────
async def faq(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = (
        "❓ <b>Частые вопросы:</b>\n\n"
        "<b>Как долго делается сайт?</b>\n"
        "5–7 рабочих дней в зависимости от пакета\n\n"
        "<b>Что нужно от меня?</b>\n"
        "Фото, тексты (помогу написать), ваши пожелания по стилю\n\n"
        "<b>Можно ли потом редактировать сайт?</b>\n"
        "Да, обучу как менять тексты и фото самостоятельно\n\n"
        "<b>Что если не понравится дизайн?</b>\n"
        "Делаю до 2 раундов правок бесплатно\n\n"
        "<b>Нужен ли мне хостинг?</b>\n"
        "Нет — всё включено. Первый месяц бесплатно\n\n"
        "<b>Работаете удалённо?</b>\n"
        "Да, со всеми клиентами работаю онлайн"
    )
    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("📋 Оставить заявку", callback_data="order")],
        [InlineKeyboardButton("⬅️ Назад", callback_data="back")],
    ])
    await q.edit_message_text(text, parse_mode="HTML", reply_markup=kb)

# ─── НАЗАД ────────────────────────────────────────────────────────────────────
async def back(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    text = (
        "Главное меню <b>WebWave</b> 👇\n\n"
        "Сайты для малого бизнеса от <b>$99</b>\n"
        "Срок: 5–7 дней · Адаптив · SEO · Поддержка"
    )
    await q.edit_message_text(text, parse_mode="HTML", reply_markup=main_keyboard())

# ─── ЗАЯВКА — ConversationHandler ─────────────────────────────────────────────
async def order_start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    await q.edit_message_text(
        "📋 <b>Оставить заявку</b>\n\n"
        "Это займёт 1 минуту — задам 3 простых вопроса.\n\n"
        "Как вас зовут? 👇",
        parse_mode="HTML"
    )
    return ASK_NAME

async def ask_business(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.user_data["name"] = update.message.text
    await update.message.reply_text(
        f"Отлично, {ctx.user_data['name']}! 👋\n\n"
        "Расскажите про ваш бизнес:\n"
        "Что за бизнес, что хотите на сайте? (2–3 предложения)"
    )
    return ASK_BUSINESS

async def ask_contact(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.user_data["business"] = update.message.text
    await update.message.reply_text(
        "Понял! Последний вопрос:\n\n"
        "Как с вами связаться?\n"
        "Напишите телефон или ваш Telegram @username"
    )
    return ASK_CONTACT

async def finish_order(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.user_data["contact"] = update.message.text
    user = update.effective_user

    # Подтверждение клиенту
    await update.message.reply_text(
        "✅ <b>Заявка принята!</b>\n\n"
        f"Имя: {ctx.user_data['name']}\n"
        f"Бизнес: {ctx.user_data['business']}\n"
        f"Контакт: {ctx.user_data['contact']}\n\n"
        "Свяжусь с вами в течение <b>1–2 часов</b> 🚀\n\n"
        "Пока можете посмотреть наш канал 👇",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("📱 Канал WebWave", url=CHANNEL_LINK)],
            [InlineKeyboardButton("🏠 Главное меню", callback_data="back")],
        ])
    )

    # Уведомление владельцу
    if OWNER_CHAT_ID and OWNER_CHAT_ID != "ВСТАВЬТЕ_ВАШ_CHAT_ID":
        msg = (
            f"🔔 <b>Новая заявка!</b>\n\n"
            f"👤 Клиент: {user.full_name} (@{user.username or 'нет'})\n"
            f"📛 Имя: {ctx.user_data['name']}\n"
            f"💼 Бизнес: {ctx.user_data['business']}\n"
            f"📞 Контакт: {ctx.user_data['contact']}\n\n"
            f"Ответить: tg://user?id={user.id}"
        )
        try:
            await ctx.bot.send_message(OWNER_CHAT_ID, msg, parse_mode="HTML")
        except Exception as e:
            log.error(f"Не смог отправить уведомление: {e}")

    return ConversationHandler.END

async def cancel(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Хорошо, заявка отменена. Возвращайтесь когда будете готовы! 😊",
        reply_markup=main_keyboard()
    )
    return ConversationHandler.END

# ─── ЗАПУСК ───────────────────────────────────────────────────────────────────
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CallbackQueryHandler(order_start, pattern="^order$")],
        states={
            ASK_NAME:     [MessageHandler(filters.TEXT & ~filters.COMMAND, ask_business)],
            ASK_BUSINESS: [MessageHandler(filters.TEXT & ~filters.COMMAND, ask_contact)],
            ASK_CONTACT:  [MessageHandler(filters.TEXT & ~filters.COMMAND, finish_order)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("portfolio", lambda u,c: portfolio(u,c)))
    app.add_handler(conv)
    app.add_handler(CallbackQueryHandler(portfolio,  pattern="^portfolio$"))
    app.add_handler(CallbackQueryHandler(prices,     pattern="^prices$"))
    app.add_handler(CallbackQueryHandler(faq,        pattern="^faq$"))
    app.add_handler(CallbackQueryHandler(back,       pattern="^back$"))

    print("✅ Бот WebWave запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()
