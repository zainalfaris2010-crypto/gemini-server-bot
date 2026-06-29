import telebot
import requests
import os

BOT_TOKEN = "8670019202:AAF3UMhCxBo_yQo9VA_GcjoZ2lVCfAd8Tx0"
API_KEY = "AQ.Ab8RN6I1FxwWYL62v5V8CcxdaWtTZML2W2NmyjekhAx2UQfDcQ"
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "🤖 أهلاً بك! أنا الفارس، تم تشغيلي من السيرفر السحابي بنجاح وبذكاء Gemini الكامل ومستقر 100% للأبد! اسألني أي شيء. ⚡")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        bot.send_chat_action(message.chat.id, 'typing')
        payload = {"contents": [{"parts": [{"text": message.text}]}]}
        response = requests.post(API_URL, json=payload, timeout=15).json()
        
        reply_text = response['candidates'][0]['content']['parts'][0]['text']
        bot.reply_to(message, reply_text)
    except Exception as e:
        bot.reply_to(message, "🤖 واجهت ضغطاً بسيطاً، أعد إرسال سؤالك الآن وسأجيبك فوراً.")

if name == "main":
    from flask import Flask
    app = Flask('')
    @app.route('/')
    def home(): return "Bot is running!"
    
    import threading
    threading.Thread(target=lambda: app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))).start()
    
    print("البوت شغال على السيرفر!")
    bot.infinity_polling()
