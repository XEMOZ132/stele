#!/usr/bin/env python3
import os
import random
import requests
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from fake_useragent import UserAgent

# ==================== WEAPONIZED CONTENT FACTORY ====================
class ChaosFactory:
    def __init__(self):
        self.ua = UserAgent()
        self.media_db = self._init_media_database()
        self.text_templates = [
            "⚠️ {target} WILL SELF-DESTRUCT IN {time} SECONDS ⚠️",
            "🚨 ALERT: CYBER WARFARE DETECTED [{code}] 🚨",
            "💣 {emoji_barrage} NUKE SEQUENCE ACTIVATED {emoji_barrage}"
        ]

    def _init_media_database(self):
        return {
            'gifs': [
                "https://media.giphy.com/media/XUFPGrX5Zis6Y/giphy.gif",
                "https://media.giphy.com/media/3o7abAHdYv77BNNGAC/giphy.gif"
            ],
            'videos': [
                "http://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4",
                "http://techslides.com/demos/sample-videos/small.mp4"
            ],
            'stickers': [
                "CAACAgIAAxkBAAIBQGWfLnlSJvDxJq9xQb9fBkfW5JFuAAJEAANSiZEj7wAB_SbQnDzSLwQ",
                "CAACAgIAAxkBAAIBQWWfLn0AAUf5xJN_7Vb7XyH7Kt3sRgACQgADUomRI6Q8AAFXSSu-0y8E"
            ],
            'documents': [
                ("https://www.africau.edu/images/default/sample.pdf", "TOP_SECRET.pdf"),
                ("http://www.pdf995.com/samples/pdf.pdf", "NUCLEAR_CODES.pdf")
            ]
        }

    def generate_emoji_barrage(self):
        return ''.join([random.choice(
            ["💥", "🔥", "☠️", "👹", "🤖", "👾", "💀"]
        ) for _ in range(random.randint(5, 15))])

    def generate_killer_text(self):
        template = random.choice(self.text_templates)
        return template.format(
            target=random.choice(["SYSTEM", "TARGET", "CHAT"]),
            time=random.randint(10, 60),
            code=f"{random.randint(1000,9999)}-{random.randint(1000,9999)}",
            emoji_barrage=self.generate_emoji_barrage()
        )

# ==================== TACTICAL NUKE LAUNCHER ====================
class TermuxAnnihilator:
    def __init__(self):
        self.factory = ChaosFactory()
        self.session = requests.Session()
        self.proxies = self._init_proxy_pool()
        self.counter = 0

    def _init_proxy_pool(self):
        return [
            "socks5://localhost:9050",  # Tor
            "http://45.77.56.102:3128",  # Public proxy
            "http://51.158.68.68:8811"   # Another public proxy
        ]

    def _get_random_proxy(self):
        return {"http": random.choice(self.proxies)} if random.random() > 0.7 else None

    def _send_telegram_payload(self, endpoint, payload):
        headers = {
            "User-Agent": self.factory.ua.random,
            "X-Custom-Header": str(random.randint(100000,999999))
        }
        try:
            self.session.post(
                endpoint,
                json=payload,
                headers=headers,
                proxies=self._get_random_proxy(),
                timeout=5
            )
            return True
        except:
            return False

    def text_armageddon(self, token, chat_id, count):
        endpoint = f"https://api.telegram.org/bot{token}/sendMessage"
        with ThreadPoolExecutor(max_workers=20) as executor:
            futures = []
            for i in range(count):  # Explicit counter
                futures.append(
                    executor.submit(
                        self._send_telegram_payload,
                        endpoint,
                        {
                            "chat_id": chat_id,
                            "text": self.factory.generate_killer_text(),
                            "parse_mode": "HTML"
                        }
                    )
                )

            for i, future in enumerate(as_completed(futures), 1):  # Fixed counter
                if future.result():
                    print(f"☢️ TEXT WARHEAD #{i} IMPACTED!")
                    os.system('termux-vibrate -d 50')

    def multi_vector_attack(self, token, chat_id, count):
        endpoints = {
            'photo': f"https://api.telegram.org/bot{token}/sendPhoto",
            'video': f"https://api.telegram.org/bot{token}/sendVideo",
            'sticker': f"https://api.telegram.org/bot{token}/sendSticker",
            'document': f"https://api.telegram.org/bot{token}/sendDocument"
        }

        for i in range(1, count+1):
            attack_type = random.choice(list(endpoints.keys()))
            payload = {"chat_id": chat_id}

            if attack_type == 'sticker':
                payload['sticker'] = random.choice(self.factory.media_db['stickers'])
            elif attack_type == 'document':
                doc_url, doc_name = random.choice(self.factory.media_db['documents'])
                payload['document'] = doc_url
                payload['caption'] = f"CLASSIFIED: {doc_name}"
            else:
                media_url = random.choice(
                    self.factory.media_db['gifs'] if attack_type == 'photo'
                    else self.factory.media_db['videos']
                )
                payload[attack_type] = media_url
                payload['caption'] = self.factory.generate_killer_text()

            if self._send_telegram_payload(endpoints[attack_type], payload):
                print(f"🚀 {attack_type.upper()} PAYLOAD #{i} DEPLOYED!")
                os.system(f'termux-notification -t "ATTACK" -c "{attack_type} bomb launched"')

# ==================== TACTICAL DEPLOYMENT ====================
if __name__ == "__main__":
    annihilator = TermuxAnnihilator()

    print(r"""
    ██████╗ ██████╗ ██╗   ██╗██████╗ ███████╗██████╗
    ██╔══██╗██╔══██╗╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
    ██████╔╝██████╔╝ ╚████╔╝ ██████╔╝█████╗  ██████╔╝
    ██╔═══╝ ██╔══██╗  ╚██╔╝  ██╔═══╝ ██╔══╝  ██╔══██╗
    ██║     ██║  ██║   ██║   ██║     ███████╗██║  ██║
    ╚═╝     ╚═╝  ╚═╝   ╚═╝   ╚═╝     ╚══════╝╚═╝  ╚═╝
    """)

    token = input("🛸 ENTER BOT TOKEN: ").strip()
    chat_id = input("🎯 ENTER TARGET CHAT ID: ").strip()

    print("\n⚡ SELECT DESTRUCTION MODE:")
    print("1. TEXT ARMAGEDDON (1000+ AI-generated messages)")
    print("2. MULTI-VECTOR CHAOS (Hybrid media attack)")
    print("3. TOTAL OBLITERATION (Both modes combined)")

    mode = int(input("💀 CHOICE (1-3): "))
    count = int(input("☢️ PAYLOAD COUNT: "))

    start_time = time.time()
    if mode == 1:
        annihilator.text_armageddon(token, chat_id, count)
    elif mode == 2:
        annihilator.multi_vector_attack(token, chat_id, count)
    else:
        annihilator.text_armageddon(token, chat_id, count//2)
        annihilator.multi_vector_attack(token, chat_id, count//2)

    print(f"\n🔥 MISSION COMPLETE IN {time.time()-start_time:.2f} SECONDS")
    os.system('termux-toast "TARGET DESTROYED"')
