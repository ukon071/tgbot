import telebot, config
import APIException, Converter
import requests

TOKEN = "8370215814:AAGiCubxFs17WWLqPcmZYRG_aMKfGY201Ww"


class APIException(Exception): pass
class Converter:
    C = {'евро':'EUR','доллар':'USD','рубль':'RUB'}
    @staticmethod
    def get_price(base,quote,amount):
        try:
            amt=float(amount)
        except:
            raise APIException("Неверное число")
        b=base.lower(); q=quote.lower()
        if b not in Converter.C or q not in Converter.C:
            raise APIException("Неверная валюта")
        if b==q: raise APIException("Одинаковые валюты")
        url=f"https://api.exchangerate.host/convert?from={Converter.C[b]}&to={Converter.C[q]}&amount={amt}"
        r=requests.get(url).json()
        if 'result' not in r: raise APIException("Ошибка API")
        return r['result']

bot=telebot.TeleBot(config.TOKEN)
@bot.message_handler(commands=['start','help'])
def h(m): bot.reply_to(m,"Формат: <валюта_от> <валюта_к> <количество>\nДоступные: /values")
@bot.message_handler(commands=['values'])
def v(m): bot.reply_to(m,"евро\nдоллар\nрубль")
@bot.message_handler(func=lambda m: True)
def c(m):
    try:
        a=m.text.split()
        if len(a)!=3: raise APIException("Неверный формат")
        res=Converter.get_price(a[0],a[1],a[2])
        bot.reply_to(m,f"{a[2]} {a[0]} = {res} {a[1]}")
    except APIException as e:
        bot.reply_to(m,f"APIException\n{e}")
    except Exception as e:
        bot.reply_to(m,f"Exception\n{e}")

bot.polling()