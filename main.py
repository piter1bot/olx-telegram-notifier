import requests
from bs4 import BeautifulSoup
import time
import os

# 🔑 Берём токен и данные из переменных окружения Railway
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
OLX_URL = os.getenv("OLX_URL")

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=data)

def get_ads():
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(OLX_URL, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    ads = []
    for item in soup.select("a.css-z3gu2d"):
        title = item.get_text(strip=True)
        link = item["href"]
        if not link.startswith("http"):
            link = "https://olx.ua" + link
        ads.append((title, link))
    return ads

def main():
    sent_ads = set()

    while True:
        try:
            ads = get_ads()
            for title, link in ads:
                if link not in sent_ads:
                    send_telegram(f"📢 Новое объявление:\n{title}\n{link}")
                    sent_ads.add(link)
            time.sleep(60)
        except Exception as e:
            print(f"Ошибка: {e}")
            time.sleep(60)

if __name__ == "__main__":
    main()
