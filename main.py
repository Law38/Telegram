
import os
import json
import urllib.request
import urllib.parse

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"

def telegram(method, data=None):
    url = API + method
    payload = urllib.parse.urlencode(data or {}).encode()
    with urllib.request.urlopen(url, data=payload, timeout=30) as r:
        return json.loads(r.read())

def send(chat_id, text):
    telegram("sendMessage", {"chat_id": chat_id, "text": text})

def main():
    try:
        with open("offset.json", "r") as f:
            offset = json.load(f).get("offset", 0)
    except FileNotFoundError:
        offset = 0

    result = telegram("getUpdates", {
        "offset": offset,
        "timeout": 0
    })

    updates = result.get("result", [])

    for update in updates:
        offset = update["update_id"] + 1
        msg = update.get("message", {})
        chat = msg.get("chat", {}).get("id")
        text = msg.get("text", "")

        if not chat:
            continue

        if text == "/start":
            send(chat, "Бот запущен! Пришли промпт для FastImg.")
        elif text == "/help":
            send(chat, "Отправь текст промпта, и я подготовлю его.")
        elif text:
            send(chat, "Твой промпт:\n\n" + text +
                 "\n\nСкопируй его и вставь в FastImg.")

    with open("offset.json", "w") as f:
        json.dump({"offset": offset}, f)

if __name__ == "__main__":
    main()
