from flask import Flask, request
import requests
import os

app = Flask(__name__)

PAGE_ACCESS_TOKEN = os.environ.get("PAGE_ACCESS_TOKEN")
VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "masterpоisk123")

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
                if event.get("message"):
                    send_message(sender_id)
    return "OK", 200

def send_message(recipient_id):
    text = (
        "Здравствуйте! 👋 Я бот МастерПоиск.\n\n"
        "Напишите кого вы ищете и в каком городе.\n"
        "Например: *маляр Таллин*\n\n"
        "Мы найдём проверенного специалиста для вас!"
    )
    requests.post(
        f"https://graph.facebook.com/v18.0/me/messages",
        params={"access_token": PAGE_ACCESS_TOKEN},
        json={"recipient": {"id": recipient_id}, "message": {"text": text}}
    )

if __name__ == "__main__":
    app.run(port=5000)