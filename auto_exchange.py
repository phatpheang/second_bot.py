from telethon import TelegramClient, events
import os

API_ID = 36508047
API_HASH = "1f5480f7967289974236f9dc1b6adef5"

SOURCE_CHANNEL = -1001725851639
DESTINATION_CHANNEL = "@phat_pheang68exchanger"

client = TelegramClient(
    "exchange68_user",
    API_ID,
    API_HASH
)

@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def handler(event):

    print("=" * 50)
    print("NEW MESSAGE DETECTED")

    if event.photo:

        print("PHOTO FOUND")

        await event.download_media(
            file="latest_board.jpg"
        )

        print("IMAGE DOWNLOADED")

        os.system("python extract_rates.py")
        os.system("python generate_board.py")

        print("CUSTOM BOARD GENERATED")

        await client.send_file(
            DESTINATION_CHANNEL,
            "final_board.png",
            caption="📈 PHAT PHEANG 68 EXCHANGE"
        )

        print("POSTED TO CHANNEL")

client.start()

print("Bot started successfully")
print("Listening to source:", SOURCE_CHANNEL)
print("Posting to:", DESTINATION_CHANNEL)

client.run_until_disconnected()