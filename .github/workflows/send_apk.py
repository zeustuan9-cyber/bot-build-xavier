import asyncio
import os
from telethon import TelegramClient

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
BOT_TOKEN = os.environ["BOT_TOKEN"]

_chat_raw = os.environ.get("CHAT_ID", "").strip()
CHAT_ID = int(_chat_raw) if _chat_raw and _chat_raw != "0" else 8727789465

APK_PATH = os.environ["APK_PATH"]
CAPTION = os.environ.get("CAPTION", "Build APK selesai")


async def main():
    client = TelegramClient("bot_session", API_ID, API_HASH)
    await client.start(bot_token=BOT_TOKEN)
    await client.send_file(CHAT_ID, APK_PATH, caption=CAPTION, force_document=True)
    await client.disconnect()


asyncio.run(main())
