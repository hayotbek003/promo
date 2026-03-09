from telethon import TelegramClient, events
import re
import asyncio

api_id = 34777735
api_hash = "0cee00297a3a89431f4fc3fdb5d49985"

# канал куда отправлять промокоды
promo_channel = "TitanCodes"

client = TelegramClient("session", api_id, api_hash)

used_codes = set()

# 6 символов + минимум одна цифра
pattern = re.compile(r'\b(?=[A-Z0-9]{6}\b)(?=.*\d)[A-Z0-9]{6}\b')


async def get_channels():
    dialogs = await client.get_dialogs()
    channels = []

    for d in dialogs:
        if d.is_channel:
            channels.append(d.entity)

    return channels


async def main():

    await client.start()

    channels = await get_channels()

    print("Найдено каналов:", len(channels))

    @client.on(events.NewMessage(chats=channels))
    async def handler(event):

        text = event.raw_text

        if not text:
            return

        codes = pattern.findall(text.upper())

        for code in codes:

            if code in used_codes:
                continue

            used_codes.add(code)

            try:
                await client.send_message(promo_channel, code)
                print("Промокод отправлен:", code)
            except Exception as e:
                print("Ошибка:", e)

    print("Скрипт работает и ждёт новые промокоды")

    await client.run_until_disconnected()


asyncio.run(main())