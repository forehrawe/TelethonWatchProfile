from telethon import TelegramClient
import asyncio
from datetime import datetime

api_id = 0
api_hash = ''

client = TelegramClient('Timer', api_id, api_hash)

async def main():
    while True:
        now = datetime.now().strftime('%H:%M')
        new_name = f'Mr | {now}'
        
        try:
            await client(UpdateProfileRequest(first_name=new_name))
        except Exception as e:
            print('Error:', e)
            await asyncio.sleep(60)

with client:
    client.loop.run_until_complete(main())