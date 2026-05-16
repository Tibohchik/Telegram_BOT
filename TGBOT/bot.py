import time, threading, schedule, telebot, random, os
import logik
import emodji
import ecology2
token = "8440302878:AAFGCY4pk-4YAkSDxMVgHcux_kAfxqHsofU"

#image = os.listdir('images')

    
    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать module
bot = telebot.TeleBot(token)
    
@bot.message_handler(commands=['start'])                                           #команда старт
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")
    #bot.reply_to(message, "/job — выдаёт случайную профессию")
    #bot.reply_to(message, "/pass — генератор паролей") 
   # bot.reply_to(message, "/timer -таймер(в секундах)")
   # bot.reply_to(message, "Повторяю основные команды: ")
   # bot.reply_to(message, "Повторяю основные команды: ")
    
@bot.message_handler(commands=['hello'])                                           #команда hello
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")
    
@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")





@bot.message_handler(commands=['ecology'])                                           #команда job bot.reply_to(message, emodji.gen_job())

def send_ecology_orig(message):
    
    bot.reply_to(message, ecology2.gen_ecology_orig())







#@bot.message_handler(commands=['photo'])                                           #команда photo
#def send_photo(message):
#    with open(f'images/{random.choice(image)}', 'rb') as f:


#        bot.send_photo(message.chat.id, f)


@bot.message_handler(commands=['pass'])                                           #команда pass
def send_pass(message):
    bot.reply_to(message, logik.password())

@bot.message_handler(commands=['job'])                                           #команда job

def send_pass(message):
    bot.reply_to(message, "Вот твоя профессия(будущая). Я угадал?")
    bot.reply_to(message, emodji.gen_job())
    
@bot.message_handler(commands=['help_timer', 'timer'])                           #команда timer
def send_welcome(message):
    bot.reply_to(message, "Привет! Чтобы используй /set <секунды> для установки таймера(главное незабудь использовать /unset для его остановки)")  

def beep(chat_id) -> None:
    """Send the beep message."""
    bot.send_message(chat_id, text='Beep!')


@bot.message_handler(commands=['set'])                                           #команда set
def set_timer(message):
    args = message.text.split()
    if len(args) > 1 and args[1].isdigit():
        sec = int(args[1])
        schedule.every(sec).seconds.do(beep, message.chat.id).tag(message.chat.id)
    else:
        bot.reply_to(message, 'Вот что ты должен написать: /set <секунды> (главное незабудь использовать /unset для его остановки)')


@bot.message_handler(commands=['unset'])                                        #команда unset
def unset_timer(message):
    schedule.clear(message.chat.id)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)
    
print('!')                                                                          #команда print("!")
# bot.polling()

threading.Thread(target=bot.polling, name='bot_polling', daemon=True).start()
while True:
    schedule.run_pending()
    time.sleep(1)



