import discord
from discord.ext import commands
import random
import os

intents = discord.Intents.default()
intents.message_content = True  # Required for reading messages

bot = commands.Bot(command_prefix='!', intents=intents)

# Fortune data structure
rarity_data = {
    "Common": {
        "chance": 45,
        "color": 0x00FF00,
        "message": "✨ Fortune smiles upon you! • 🟩 Common Rarity",
        "image": "images/Blessings1.jpg"
    },
    "Rare": {
        "chance": 33,
        "color": 0x0000FF,
        "message": "🌟 Luck is on your side! • 🔵 Rare Rarity",
        "image": "images/Blessings2.jpg"
    },
    "Epic": {
        "chance": 10,
        "color": 0x800080,
        "message": "💫 An epic twist of fate appears! • 🔺 Epic Rarity",
        "image": "images/Blessings3.jpg"
    },
    "Legendary": {
        "chance": 7,
        "color": 0xFFD700,
        "messages": [
            "🌈 Myra has granted you a legendary boon. Your gold chests overflow with glittering promise.",
            "🌟 Myra whispers your name through the summoning veil. Expect greatness.",
            "🛸 The wheels of fate spin golden. Your carriages will arrive blessed."
        ],
        "image": "images/Blessings3.jpg"
    },
    "Mythic": {
        "chance": 5,
        "color": 0xFF0000,
        "messages": [
            "🔥 *Myra’s blazing favor ignites your fortune.*\nFor the next **3 hours**, the treasures within gold chests will heed your call — power and wealth surge toward you like never before.",
            "🔥 *The chaotic winds of Myra swirl around you.*\nFor the next **3 hours**, the summons you pull will be of higher quality — mighty allies arise to fight by your side.",
            "🔥 *Myra’s crimson gaze rests upon you.*\nFor the next **3 hours**, your carriages will be bountiful — their gifts overflowing with rare and wondrous bounty."
        ],
        "images": [
            "images/mythic_chest.jpg",
            "images/mythic_summon.jpg",
            "images/mythic_carriage.jpg"
        ]
    }
}

cooldowns = {}

@bot.command(name='bless')
async def bless(ctx):
    user_id = str(ctx.author.id)
    now = discord.utils.utcnow()

    # 24h cooldown
    if user_id in cooldowns:
        delta = now - cooldowns[user_id]
        if delta.total_seconds() < 86400:
            remaining = 86400 - delta.total_seconds()
            hours = int(remaining // 3600)
            minutes = int((remaining % 3600) // 60)
            await ctx.send(f"⏳ You must wait {hours}h {minutes}m before receiving another blessing.")
            return

    cooldowns[user_id] = now

    roll = random.randint(1, 100)
    result = None
    cumulative = 0

    for rarity, data in rarity_data.items():
        cumulative += data["chance"]
        if roll <= cumulative:
            result = rarity
            break

    if not result:
        result = "Mythic"

    embed = discord.Embed(title=f"{result} Blessing from Myra", color=rarity_data[result]["color"])

    if result == "Legendary":
        message = random.choice(rarity_data[result]["messages"])
        image_path = rarity_data[result]["image"]
    elif result == "Mythic":
        index = random.randint(0, 2)
        message = rarity_data[result]["messages"][index]
        image_path = rarity_data[result]["images"][index]
    else:
        message = rarity_data[result]["message"]
        image_path = rarity_data[result]["image"]

    embed.description = message

    file = discord.File(image_path, filename="blessing.jpg")
    embed.set_image(url="attachment://blessing.jpg")

    await ctx.send(file=file, embed=embed)

bot.run(os.getenv("DISCORD_TOKEN"))