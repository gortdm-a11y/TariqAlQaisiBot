from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

# استبدل TOKEN بالتوكن الخاص بك من BotFather
TOKEN = '8586737223:AAGB0Kcu6uQKQCfjVsURBnkJCz_24ovSeVM'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('أهلاً بك! أرسل لي أي بيت شعري وسأقوم بتقطيعه وتصحيحه لك.')

async def check_poem(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    # هنا ستضع منطق التصحيح لاحقاً
    await update.message.reply_text(f'جاري تحليل البيت: {user_text}')

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), check_poem))
    app.run_polling()
