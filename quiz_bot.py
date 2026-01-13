# quiz_bot.py
import os
import random
from dotenv import load_dotenv
import telebot

# .env faylni o'qish
load_dotenv()

# Bot tokenini olish
TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

# =========================
# Units va so'zlar
# =========================
units = {
    1: {
        "afraid": "qo'rqqan, cho'chigan",
        "agree": "fikriga qo'shilmoq",
        "angry": "jahli chiqqan",
        "arrive": "yetib kelmoq",
        "attack": "hujum qilmoq",
        "bottom": "tagi, pasti",
        "clever": "aqilli, ziyrak",
        "cruel": "shafqatsiz",
        "finally": "ahiyri, vanihoyat",
        "hide": "yashirinmoq",
        "hunt": "ov qilmoq",
        "lot": "juda ko'p",
        "middle": "o'rta, markaz",
        "moment": "sekund, on",
        "pleased": "hursand, mamnun",
        "promise": "va'da bermoq",
        "reply": "javob bermoq",
        "safe": "hafsiz, behatar",
        "trick": "hiyla, nayrang",
        "well": "yaxshi"
    },
    2: {
        "adventure": "sarguzasht",
        "approach": "yaqin kelmoq",
        "carefully": "e'tibor bilan",
        "chemical": "kimyoviy modda",
        "create": "yaratmoq, yasamoq",
        "evil": "yomon, yovuz",
        "experiment": "tajriba, sinov",
        "kill": "o'ldirmoq",
        "laboratory": "labaratoriya",
        "laugh": "kulgi",
        "loud": "shovqinli, baland",
        "nervous": "xavotirlangan",
        "noise": "shovqin",
        "project": "loyiha, yumush",
        "scare": "qo'rqitmoq",
        "secret": "sir",
        "shout": "baqirmoq, qichqirmoq",
        "smell": "hidlamoq",
        "terrible": "juda yomon",
        "worse": "yomonroq"
    },
    3: {
        "alien": "o'zga sayyoralik",
        "among": "orasida, ichida",
        "chart": "grafik jadval, diagramma",
        "cloud": "bulut",
        "comprehend": "tushunmoq",
        "describe": "ta'riflamoq",
        "ever": "qachon bo'lsa ham",
        "fail": "muvaffaqiyatsizlikka uchramoq",
        "friendly": "do'stona, mehribon",
        "grade": "baho",
        "instead": "o'rniga",
        "library": "kutubxona",
        "planet": "sayyora",
        "report": "hisobot",
        "several": "bir nechta, bir talay",
        "solve": "hal qilmoq, yechmoq",
        "suddenly": "to'satdan, birdaniga",
        "suppose": "faraz qilmoq",
        "universe": "olam, koinot",
        "view": "ko'rmoq, qaramoq"
    },
    4: {
        "appropriate": "mos, to'g'ri",
        "avoid": "yaqinlashmaslik",
        "behave": "o'zini tutmoq",
        "calm": "hotirjam",
        "concern": "tashvish, g'am",
        "content": "hursand, shod",
        "expect": "umid qilmoq, kutmoq",
        "frequently": "tez-tez",
        "habit": "odat",
        "instruct": "ko'rsatma bermoq",
        "issue": "masala, muammo",
        "none": "hech qancha",
        "patient": "sabrli, toqatli",
        "positive": "ijobiy",
        "punish": "jazolamoq",
        "represent": "vakil bo'lmoq",
        "shake": "silkitmoq, siltamoq",
        "spread": "tarqatmoq, surkamoq",
        "stroll": "sayir qilmoq",
        "village": "qishloq"
    },
    5: {
        "aware": "xabardor, ogoh",
        "badly": "yomon, jiddiy",
        "belong": "tegishli bo'lmoq",
        "continue": "davom ettirmoq",
        "error": "xato",
        "experience": "taassurot, kechinma",
        "field": "keng maydon, dala",
        "hurt": "jarohat yetkazmoq",
        "judgment": "qaror, fikr",
        "likely": "ehtimol, balki",
        "normal": "odatiy, har doimgi",
        "rare": "kamdan-kam, noyob",
        "relax": "dam olmoq",
        "request": "so'ramoq",
        "reside": "istiqomat qilmoq",
        "result": "natija, oqibat",
        "roll": "yumalatmoq",
        "since": "dan beri",
        "visible": "ko'zga ko'rinadigan",
        "wild": "yovvoyi"
    },
    6: {
        "advantage": "ustun jihat, foyda",
        "cause": "sabab bo'lmoq",
        "choice": "tanlash imkoniyati",
        "community": "jamiyat, jamoa",
        "dead": "o'lgan, o'lik",
        "distance": "masofa",
        "escape": "qochib qutilmoq",
        "face": "duch kelmoq",
        "follow": "ergashmoq, amal qilmoq",
        "fright": "qo'rquv, vahima",
        "ghost": "rux, arvox",
        "individual": "indvid, kishi",
        "pet": "uy hayvoni",
        "reach": "yetib bormoq",
        "return": "qaytib kelmoq",
        "survive": "tirik qolmoq",
        "upset": "xafa, tushkun",
        "voice": "ovoz, tovush",
        "weather": "ob-havo",
        "wise": "aqilli, dono"
    },
    7: {
        "allow": "ruxsat bermoq",
        "announce": "e'lon qilmoq",
        "beside": "yonma-yon",
        "challenge": "qiyinchilik",
        "claim": "tasdiqlamoq",
        "condition": "holat, ahvol",
        "contribute": "hissa qo'shmoq",
        "difference": "farq, tafovut",
        "divide": "taqsimlamoq, bo'lmoq",
        "expert": "eskpert, mutaxassis",
        "famous": "mashxur",
        "force": "kuch, qudrat",
        "harm": "jabr, jarohat",
        "lay": "qo'ymoq",
        "peace": "tinclik",
        "prince": "shaxzoda",
        "protect": "himoya qilmoq",
        "sense": "his qilmoq",
        "sudden": "to'satdan, kutilmaganda",
        "therefore": "shuning uchun"
    }
}

# =========================
# Savol yaratish funksiyasi
# =========================
def generate_question_for_unit(unit_num):
    word, correct_meaning = random.choice(list(units[unit_num].items()))
    
    # Noto'g'ri javoblar
    all_meanings = [v for u in units.values() for v in u.values() if v != correct_meaning]
    wrong_answers = random.sample(all_meanings, 3)
    
    options = wrong_answers + [correct_meaning]
    random.shuffle(options)
    
    correct_index = options.index(correct_meaning) + 1
    return word, options, correct_index

# =========================
# Foydalanuvchi holati
# =========================
user_state = {}

# =========================
# /start komandasi
# =========================
@bot.message_handler(commands=['start'])
def start(message):
    user_state[message.chat.id] = {
        "unit_order": [1,2,3,4,5,6,7]*5,  # har unitdan 5 tadan savol
        "current_index": 0,
        "correct_index": None
    }
    send_next_question(message)

# =========================
# Savolni yuborish
# =========================
def send_next_question(message):
    state = user_state[message.chat.id]
    if state["current_index"] >= len(state["unit_order"]):
        bot.send_message(message.chat.id, "🏁 Test tugadi!")
        return
    unit_num = state["unit_order"][state["current_index"]]
    word, options, correct_index = generate_question_for_unit(unit_num)
    state["correct_index"] = correct_index
    state["current_word"] = word
    
    options_text = "\n".join([f"{i+1}. {opt}" for i,opt in enumerate(options)])
    bot.send_message(message.chat.id, f"'{word}' so'zi qaysi ma'noga ega?\n{options_text}")

# =========================
# Javobni tekshirish
# =========================
@bot.message_handler(func=lambda message: True)
def handle_answer(message):
    if message.chat.id not in user_state:
        bot.send_message(message.chat.id, "Avval /start yozing!")
        return
    state = user_state[message.chat.id]
    
    try:
        answer = int(message.text)
    except ValueError:
        bot.send_message(message.chat.id, "Faqat 1, 2, 3 yoki 4 raqamini yozing!")
        return
    
    correct_meaning = units[state["unit_order"][state["current_index"]]][state["current_word"]]
    
    if answer == state["correct_index"]:
        bot.send_message(message.chat.id, "✅ To'g'ri!")
    else:
        bot.send_message(message.chat.id, f"❌ Noto'g'ri! To'g'ri javob: {correct_meaning}")
    
    state["current_index"] += 1
    send_next_question(message)

# =========================
# Botni ishga tushirish
# =========================
bot.infinity_polling()
