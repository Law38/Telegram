import os
import json
import urllib.request
import urllib.parse

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}/"

offset = 0

def send(chat_id, text):
    data = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": text
    }).encode()
    urllib.request.urlopen(API + "sendMessage", data=data)

def get_updates():
    global offset
    url = API + f"getUpdates?offset={offset}&timeout=20"
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.loads(r.read())

def main():
    global offset
    send_to = None

    print("Bot started")

    while True:
        try:
            updates = get_updates()

            for update in updates.get("result", []):
                offset = update["update_id"] + 1
                msg = update.get("message", {})
                chat = msg.get("chat", {}).get("id")
                text = msg.get("text", "")

                if not chat:
                    continue

                if text == "/start":
                    send(chat, "Бот работает! Пришли промпт для FastImg.")
                elif text == "/help":
                    send(chat, "Отправь промпт. Я подготовлю его для генерации.")
                elif text:
                    send(chat, "Твой промпт:\n\n" + text +
                         "\n\nСкопируй его и вставь в FastImg.")

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()