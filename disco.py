# import discord
# import subprocess
# import os
# import asyncio
# import threading
# import shutil
# import requests
# from discord.ext import commands
# from urllib.parse import urlparse

# # --- KONFIGURASI ---
# BOT_TOKEN = ""
# CHANNEL_ID = 123456789012345678   # Ganti ke channel ID
# PASSWORD = "william"
# MAX_FILE_SIZE = 100 * 1024 * 1024  # 100 MB
# # -------------------

# intents = discord.Intents.default()
# intents.message_content = True
# intents.guilds = True
# intents.members = True
# bot = commands.Bot(command_prefix="!", intents=intents)

# # Manajemen proses PowerShell
# powershell_proc = None
# powershell_queue = asyncio.Queue()
# keep_alive = True


# def start_powershell():
#     global powershell_proc
#     if powershell_proc and powershell_proc.poll() is None:
#         return

#     powershell_proc = subprocess.Popen(
#         ["powershell.exe", "-NoLogo", "-ExecutionPolicy", "Bypass", "-Command", "-"],
#         stdin=subprocess.PIPE,
#         stdout=subprocess.PIPE,
#         stderr=subprocess.PIPE,
#         text=True,
#         universal_newlines=True,
#         bufsize=1,
#         cwd=os.getcwd()
#     )

#     def forward_stream(stream, queue):
#         for line in iter(stream.readline, ''):
#             try:
#                 asyncio.run_coroutine_threadsafe(queue.put(f"out:{line}"), bot.loop)
#             except:
#                 break
#         stream.close()

#     threading.Thread(target=forward_stream, args=(powershell_proc.stdout, powershell_queue), daemon=True).start()
#     threading.Thread(target=forward_stream, args=(powershell_proc.stderr, powershell_queue), daemon=True).start()


# async def read_queue_and_send(channel):
#     buffer = ""
#     while keep_alive:
#         try:
#             line = await asyncio.wait_for(powershell_queue.get(), timeout=1.0)
#             if line.startswith("out:"):
#                 buffer += line[4:]
#                 # kirim tiap kali buffer sudah agak panjang atau ada newline
#                 if len(buffer) > 500 or "\n" in buffer:
#                     await channel.send(f"```\n{buffer.strip()}\n```")
#                     buffer = ""
#         except asyncio.TimeoutError:
#             continue
#         except Exception as e:
#             await channel.send(f"[Error] {e}")
#     if buffer.strip():
#         await channel.send(f"```\n{buffer.strip()}\n```")


# @bot.event
# async def on_ready():
#     print(f"Client terhubung sebagai {bot.user}")
#     channel = bot.get_channel(CHANNEL_ID)
#     if channel:
#         await channel.send("🟢 **Client aktif dan siap menerima perintah.**")
#         bot.loop.create_task(read_queue_and_send(channel))


# @bot.command(name="auth")
# async def auth(ctx, password: str):
#     if password != PASSWORD:
#         await ctx.send("❌ Password salah.")
#         return False
#     await ctx.send("✅ **Otorisasi berhasil.**")
#     ctx.bot.authorized = True
#     return True


# @bot.command(name="cmd")
# async def run_command(ctx, *, command):
#     if not hasattr(ctx.bot, 'authorized') or not ctx.bot.authorized:
#         await ctx.send("🔒 Harap jalankan `!auth <password>` terlebih dahulu.")
#         return

#     global powershell_proc
#     if not powershell_proc or powershell_proc.poll() is not None:
#         start_powershell()
#         await asyncio.sleep(0.3)

#     try:
#         # kasih marker akhir biar pasti output selesai
#         powershell_proc.stdin.write(command + "; echo END_OF_CMD\n")
#         powershell_proc.stdin.flush()
#         await ctx.send(f"💻 Menjalankan: `{command}`")
#     except Exception as e:
#         await ctx.send(f"❌ Gagal: {e}")


# # --- DOWNLOAD FILE ---
# @bot.command(name="download")
# async def download_file(ctx, *, filepath: str):
#     if not hasattr(ctx.bot, 'authorized') or not ctx.bot.authorized:
#         return

#     filepath = filepath.strip()
#     if not os.path.exists(filepath):
#         await ctx.send(f"❌ File tidak ditemukan: `{filepath}`")
#         return
#     if not os.path.isfile(filepath):
#         await ctx.send(f"❌ Path adalah direktori, bukan file: `{filepath}`")
#         return

#     file_size = os.path.getsize(filepath)
#     if file_size > MAX_FILE_SIZE:
#         await ctx.send(f"❌ File terlalu besar ({file_size} bytes). Maksimal {MAX_FILE_SIZE // (1024*1024)} MB.")
#         return

#     try:
#         await ctx.send(f"📤 Mengirim `{filepath}`...", file=discord.File(filepath))
#     except Exception as e:
#         await ctx.send(f"❌ Gagal kirim file: {e}")


# # --- UPLOAD FILE ---
# @bot.command(name="upload")
# async def upload_file(ctx, url: str = None, target_dir: str = None):
#     if not hasattr(ctx.bot, 'authorized') or not ctx.bot.authorized:
#         return

#     if target_dir is None:
#         target_dir = os.getcwd()
#     os.makedirs(target_dir, exist_ok=True)

#     if ctx.message.attachments:
#         for attachment in ctx.message.attachments:
#             if attachment.size > MAX_FILE_SIZE:
#                 await ctx.send(f"📎 `{attachment.filename}` terlalu besar, dilewati.")
#                 continue
#             save_path = os.path.join(target_dir, attachment.filename)
#             try:
#                 await attachment.save(save_path)
#                 await ctx.send(f"📥 `{attachment.filename}` berhasil disimpan di `{save_path}`")
#             except Exception as e:
#                 await ctx.send(f"❌ Gagal simpan `{attachment.filename}`: {e}")
#         return

#     if url:
#         filename = os.path.basename(urlparse(url).path) or "downloaded_file.bin"
#         save_path = os.path.join(target_dir, filename)
#         try:
#             with requests.get(url, stream=True, timeout=10) as r:
#                 r.raise_for_status()
#                 with open(save_path, 'wb') as f:
#                     shutil.copyfileobj(r.raw, f)
#             await ctx.send(f"📥 `{filename}` berhasil diunduh ke `{save_path}`")
#         except Exception as e:
#             await ctx.send(f"❌ Gagal download dari URL: {e}")
#     else:
#         await ctx.send("⚠️ Gunakan: `!upload <url> <folder_tujuan>` atau lampirkan file.")


# @bot.command(name="kill")
# async def kill(ctx):
#     if not hasattr(ctx.bot, 'authorized') or not ctx.bot.authorized:
#         return
#     global keep_alive
#     keep_alive = False
#     if powershell_proc:
#         powershell_proc.kill()
#     await ctx.send("💀 Client dimatikan.")
#     await bot.close()
#     os._exit(0)


# @bot.event
# async def on_message(message):
#     await bot.process_commands(message)


# if __name__ == "__main__":
#     bot.authorized = False
#     try:
#         bot.run(BOT_TOKEN)
#     except Exception as e:
#         print(f"[FATAL] {e}")


import discord
import subprocess
import os
import asyncio
import threading
import shutil
import requests
from discord.ext import commands
from urllib.parse import urlparse

# --- KONFIGURASI ---
BOT_TOKEN = ""
CHANNEL_ID = 123456789012345678   # Ganti ke channel ID
PASSWORD = ""
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100 MB
# -------------------

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Manajemen proses PowerShell
powershell_proc = None
powershell_queue = asyncio.Queue()
keep_alive = True


def start_powershell():
    global powershell_proc
    if powershell_proc and powershell_proc.poll() is None:
        return

    powershell_proc = subprocess.Popen(
        ["powershell.exe", "-NoLogo", "-ExecutionPolicy", "Bypass", "-Command", "-"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        universal_newlines=True,
        bufsize=1,
        cwd=os.getcwd()
    )

    def forward_stream(stream, queue):
        for line in iter(stream.readline, ''):
            try:
                asyncio.run_coroutine_threadsafe(queue.put(f"out:{line}"), bot.loop)
            except:
                break
        stream.close()

    threading.Thread(target=forward_stream, args=(powershell_proc.stdout, powershell_queue), daemon=True).start()
    threading.Thread(target=forward_stream, args=(powershell_proc.stderr, powershell_queue), daemon=True).start()


async def read_queue_and_send(channel):
    buffer = ""
    while keep_alive:
        try:
            line = await asyncio.wait_for(powershell_queue.get(), timeout=1.0)
            if line.startswith("out:"):
                content = line[4:]
                if "END_OF_CMD" in content:
                    # kirim hasil lengkap, reset buffer
                    if buffer.strip():
                        await channel.send(f"```\n{buffer.strip()}\n```")
                    buffer = ""
                else:
                    buffer += content
        except asyncio.TimeoutError:
            continue
        except Exception as e:
            await channel.send(f"[Error] {e}")
    if buffer.strip():
        await channel.send(f"```\n{buffer.strip()}\n```")


@bot.event
async def on_ready():
    print(f"Client terhubung sebagai {bot.user}")
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        await channel.send("🟢 **Client aktif dan siap menerima perintah.**")
        bot.loop.create_task(read_queue_and_send(channel))


@bot.command(name="auth")
async def auth(ctx, password: str):
    if password != PASSWORD:
        await ctx.send("❌ Password salah.")
        return False
    await ctx.send("✅ **Otorisasi berhasil.**")
    ctx.bot.authorized = True
    return True


@bot.command(name="cmd")
async def run_command(ctx, *, command):
    if not hasattr(ctx.bot, 'authorized') or not ctx.bot.authorized:
        await ctx.send("🔒 Harap jalankan `!auth <password>` terlebih dahulu.")
        return

    global powershell_proc
    if not powershell_proc or powershell_proc.poll() is not None:
        start_powershell()
        await asyncio.sleep(0.3)

    try:
        # tambahkan marker biar output 1 perintah utuh
        powershell_proc.stdin.write(command + "\n")
        powershell_proc.stdin.write("echo END_OF_CMD\n")
        powershell_proc.stdin.flush()
        await ctx.send(f"💻 Menjalankan: `{command}`")
    except Exception as e:
        await ctx.send(f"❌ Gagal: {e}")


# --- DOWNLOAD FILE ---
@bot.command(name="download")
async def download_file(ctx, *, filepath: str):
    if not hasattr(ctx.bot, 'authorized') or not ctx.bot.authorized:
        return

    filepath = filepath.strip()
    if not os.path.exists(filepath):
        await ctx.send(f"❌ File tidak ditemukan: `{filepath}`")
        return
    if not os.path.isfile(filepath):
        await ctx.send(f"❌ Path adalah direktori, bukan file: `{filepath}`")
        return

    file_size = os.path.getsize(filepath)
    if file_size > MAX_FILE_SIZE:
        await ctx.send(f"❌ File terlalu besar ({file_size} bytes). Maksimal {MAX_FILE_SIZE // (1024*1024)} MB.")
        return

    try:
        await ctx.send(f"📤 Mengirim `{filepath}`...", file=discord.File(filepath))
    except Exception as e:
        await ctx.send(f"❌ Gagal kirim file: {e}")


# --- UPLOAD FILE ---
@bot.command(name="upload")
async def upload_file(ctx, url: str = None, target_dir: str = None):
    if not hasattr(ctx.bot, 'authorized') or not ctx.bot.authorized:
        return

    if target_dir is None:
        target_dir = os.getcwd()
    os.makedirs(target_dir, exist_ok=True)

    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            if attachment.size > MAX_FILE_SIZE:
                await ctx.send(f"📎 `{attachment.filename}` terlalu besar, dilewati.")
                continue
            save_path = os.path.join(target_dir, attachment.filename)
            try:
                await attachment.save(save_path)
                await ctx.send(f"📥 `{attachment.filename}` berhasil disimpan di `{save_path}`")
            except Exception as e:
                await ctx.send(f"❌ Gagal simpan `{attachment.filename}`: {e}")
        return

    if url:
        filename = os.path.basename(urlparse(url).path) or "downloaded_file.bin"
        save_path = os.path.join(target_dir, filename)
        try:
            with requests.get(url, stream=True, timeout=10) as r:
                r.raise_for_status()
                with open(save_path, 'wb') as f:
                    shutil.copyfileobj(r.raw, f)
            await ctx.send(f"📥 `{filename}` berhasil diunduh ke `{save_path}`")
        except Exception as e:
            await ctx.send(f"❌ Gagal download dari URL: {e}")
    else:
        await ctx.send("⚠️ Gunakan: `!upload <url> <folder_tujuan>` atau lampirkan file.")


@bot.command(name="kill")
async def kill(ctx):
    if not hasattr(ctx.bot, 'authorized') or not ctx.bot.authorized:
        return
    global keep_alive
    keep_alive = False
    if powershell_proc:
        powershell_proc.kill()
    await ctx.send("💀 Client dimatikan.")
    await bot.close()
    os._exit(0)


@bot.event
async def on_message(message):
    await bot.process_commands(message)


if __name__ == "__main__":
    bot.authorized = False
    try:
        bot.run(BOT_TOKEN)
    except Exception as e:
        print(f"[FATAL] {e}")
