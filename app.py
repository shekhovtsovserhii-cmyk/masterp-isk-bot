from flask import Flask, request
import requests
import os

app = Flask(__name__)

PAGE_ACCESS_TOKEN = os.environ.get("PAGE_ACCESS_TOKEN")
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "masterpоisk123")

# База специалистов
SPECIALISTS = {
    "репетитор": {
        "name": "Репетитор по математике и химии",
        "info": "Опыт 25 лет, 2-12 классы, подготовка к экзаменам",
        "contact": "Телефон: 5548833",
        "price": "от 12.5€/урок"
    },
    "математика": {
        "name": "Репетитор по математике и химии",
        "info": "Опыт 25 лет, 2-12 классы, подготовка к экзаменам",
        "contact": "Телефон: 5548833",
        "price": "от 12.5€/урок"
    },
    "визажист": {
        "name": "Карина — визажист",
        "info": "Макияж для мероприятий, фотосессий, выпускных. Адрес: Sõle 25B",
        "contact": "Запись в личные сообщения страницы МастерПоиск",
        "price": "Макияж от 35€, полный образ от 60€"
    },
    "макияж": {
        "name": "Карина — визажист",
        "info": "Макияж для мероприятий, фотосессий, выпускных. Адрес: Sõle 25B",
        "contact": "Запись в личные сообщения страницы МастерПоиск",
        "price": "Макияж от 35€, полный образ от 60€"
    },
    "окна": {
        "name": "Ремонт окон и дверей",
        "info": "Регулировка, замена уплотнителей, ремонт стеклопакетов. Работаем быстро и с гарантией",
        "contact": "Телефон: +372 5624 1018 | Email: jkaknaservise1@gmail.com",
        "price": "Уточняйте по телефону"
    },
    "двери": {
        "name": "Ремонт окон и дверей",
        "info": "Регулировка, замена уплотнителей, устранение сквозняков",
        "contact": "Телефон: +372 5624 1018 | Email: jkaknaservise1@gmail.com",
        "price": "Уточняйте по телефону"
    },
    "татуировка": {
        "name": "Студия татуировок Svetlov",
        "info": "Комфортная студия, стерильность, уникальные эскизы",
        "contact": "Instagram: @svetlov.tattoo или личные сообщения",
        "price": "Уточняйте индивидуально"
    },
    "тату": {
        "name": "Студия татуировок Svetlov",
        "info": "Комфортная студия, стерильность, уникальные эскизы",
        "contact": "Instagram: @svetlov.tattoo или личные сообщения",
        "price": "Уточняйте индивидуально"
    },
    "маникюр": {
        "name": "Мастер маникюра",
        "info": "Комбинированный маникюр, гель-лак, наращивание. Põhja-Tallinn, Sõle tn. Работает вечером и в выходные",
        "contact": "Запись в личные сообщения страницы МастерПоиск",
        "price": "Маникюр от 30€, наращивание от 35€"
    },
}

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "Ошибка верификации", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    if data.get("object") == "page":
        for entry in data["entry"]:
            for event in entry.get("messaging", []):
                sender_id = event["sender"]["id"]
                if event.get("message") and event["message"].get("text"):
                    user_text = event["message"]["text"].lower()
                    reply = find_specialist(user_text)
                    send_message(sender_id, reply)
    return "OK", 200

def find_specialist(text):
    for keyword, specialist in SPECIALISTS.items():
        if keyword in text:
            return (
                f"✅ Нашли специалиста для вас!\n\n"
                f"👤 {specialist['name']}\n"
                f"ℹ️ {specialist['info']}\n"
                f"📞 {specialist['contact']}\n"
                f"💰 {specialist['price']}\n\n"
                f"Если нужен другой специалист — просто напишите кого ищете!"
            )
    
    return (
        "Здравствуйте! 👋 Я бот МастерПоиск.\n\n"
        "Напишите кого вы ищете и в каком городе.\n"
        "Например: *маникюр Таллин* или *репетитор*\n\n"
        "Сейчас в нашей базе:\n"
        "• Репетитор (математика, химия)\n"
        "• Визажист\n"
        "• Ремонт окон и дверей\n"
        "• Татуировки\n"
        "• Маникюр\n\n"
        "Мы найдём проверенного специалиста для вас!"
    )

def send_message(recipient_id, text):
    requests.post(
        "https://graph.facebook.com/v18.0/me/messages",
        params={"access_token": PAGE_ACCESS_TOKEN},
        json={"recipient": {"id": recipient_id}, "message": {"text": text}}
    )

if __name__ == "__main__":
    app.run(port=5000)
