import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from googletrans import Translator

# إعدادات التسجيل
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# إنشاء مترجم
translator = Translator()

# TOKEN من متغيرات البيئة
TOKEN = os.getenv('BOT_TOKEN')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """أمر البداية"""
    await update.message.reply_text(
        '👋 أهلاً بك في بوت الترجمة!\n\n'
        'أرسل أي نص وسأترجمه تلقائياً:\n'
        '🔄 العربية ⇄ الإنجليزية\n\n'
        'أو استخدم: /translate [اللغة] [النص]'
    )

async def translate_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """ترجمة النصوص تلقائياً"""
    text = update.message.text
    
    # تحديد اللغة المستهدفة
    detected = translator.detect(text)
    
    if detected.lang == 'ar':
        target = 'en'
        target_name = 'الإنجليزية'
    else:
        target = 'ar'
        target_name = 'العربية'
    
    # الترجمة
    translated = translator.translate(text, dest=target)
    
    await update.message.reply_text(
        f'📝 **النص الأصلي:**\n{text}\n\n'
        f'🔤 **الترجمة إلى {target_name}:**\n{translated.text}',
        parse_mode='Markdown'
    )

async def translate_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """أمر الترجمة اليدوي"""
    if len(context.args) < 2:
        await update.message.reply_text(
            '⚠️ الاستخدام: /translate [en/ar] [النص]\n'
            'مثال: /translate en مرحبا بالعالم'
        )
        return
    
    target_lang = context.args[0]
    text = ' '.join(context.args[1:])
    
    try:
        translated = translator.translate(text, dest=target_lang)
        await update.message.reply_text(f'🔄 {translated.text}')
    except Exception as e:
        await update.message.reply_text(f'❌ خطأ: {str(e)}')

def main():
    """تشغيل البوت"""
    application = Application.builder().token(TOKEN).build()
    
    # إضافة المعالجات
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('translate', translate_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate_text))
    
    # تشغيل البوت
    application.run_polling()

if __name__ == '__main__':
    main()
