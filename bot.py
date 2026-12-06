import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from flask import Flask

API_TOKEN = '9248799438:AAFPr99HUDTQuBg4aLOiaGXY756IChVVNNE'
bot = telebot.TeleBot(API_TOKEN)
server = Flask(__name__)

@bot.message_handler(commands=['start', 'menu'])
def show_main_menu(message):
    kullanici_adi = message.from_user.first_name
    bakiye = "0.00"
    
    text = (
        f"🏠 **Ana Menü**\n\n"
        f"👤 {kullanici_adi} · 💰 ${bakiye}\n\n"
        f"Ne yapmak istersin?"
    )
    
    markup = InlineKeyboardMarkup()
    markup.row_width = 2
    
    btn_anahtar = InlineKeyboardButton("🛍️ Anahtar Al", callback_data="anahtar_al")
    btn_hesabim = InlineKeyboardButton("👤 Hesabım", callback_data="hesabim")
    btn_gecmis = InlineKeyboardButton("📦 Geçmiş", callback_data="gecmis")
    btn_bakiye = InlineKeyboardButton("💰 Bakiye Yükle", callback_data="bakiye_yukle")
    btn_reset = InlineKeyboardButton("🔄 Key Reset", callback_data="key_reset")
    btn_dil = InlineKeyboardButton("🌐 Dil / Language", callback_data="dil")
    btn_site = InlineKeyboardButton("🌐 Siteye Git ↗️", url="https://ornek-site.com")
    
    markup.add(btn_anahtar)
    markup.add(btn_hesabim, btn_gecmis)
    markup.add(btn_bakiye, btn_reset)
    markup.add(btn_dil, btn_site)
    
    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    if call.data == "anahtar_al":
        bot.answer_callback_query(call.id, "Anahtar Al menüsü açılıyor...")
        bot.send_message(call.message.chat.id, "Lütfen almak istediğiniz anahtar türünü seçin.")
    elif call.data == "hesabim":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, f"👤 Hesap Bilgileriniz:\nAd: {call.from_user.first_name}\nBakiye: $0.00")
    elif call.data == "gecmis":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "📦 Henüz bir işlem geçmişiniz bulunmuyor.")
    elif call.data == "bakiye_yukle":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "💰 Bakiye yüklemek için lütfen talimatları izleyin.")
    elif call.data == "key_reset":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "🔄 Reset istenecek bir key bulunamadı.")
    elif call.data == "dil":
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, "🌐 Mevcut dil: Türkçe")

@server.route('/')
def webhook():
    bot.remove_webhook()
    bot.set_webhook(url='https://your-render-app-url.onrender.com/' + API_TOKEN)
    return "Bot is running!", 200

if __name__ == "__main__":
    import threading
    def run_bot():
        bot.infinity_polling(none_stop=True)
    
    t = threading.Thread(target=run_bot)
    t.daemon = True
    t.start()
    
    server.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
