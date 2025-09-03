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
BOT_TOKEN = ""        # Ganti
CHANNEL_ID = 1412054201453777041             # Ganti
PASSWORD = ""             # Ganti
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
        ["powershell.exe", "-NoLogo"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding='utf-8',
        errors='replace',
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
                buffer += line[4:]
                if '\n' in buffer or len(buffer) > 500:
                    await channel.send(f"```\n{buffer}```")
                    buffer = ""
        except asyncio.TimeoutError:
            continue
        except Exception as e:
            await channel.send(f"[Error] {e}")
    if buffer:
        await channel.send(f"```\n{buffer}```")

# @bot.event
# async def on_ready():
#     print(f"Client terhubung sebagai {bot.user}")
#     channel = bot.get_channel(CHANNEL_ID)
#     if channel:
#         await channel.send("🟢 **Client aktif dan siap menerima perintah.**")

@bot.event
async def on_ready():
    print(f"Client terhubung sebagai {bot.user}")
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        await channel.send("🟢 **Client aktif dan siap menerima perintah.**")
        # Mulai task untuk membaca output PowerShell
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

    if command.strip().lower() == "exit":
        if powershell_proc:
            try:
                powershell_proc.stdin.write("exit\n")
                powershell_proc.stdin.flush()
                powershell_proc.wait(timeout=3)
            except:
                powershell_proc.kill()
            powershell_proc = None
        await ctx.send("🛑 Sesi PowerShell ditutup.")
        return

    if not powershell_proc or powershell_proc.poll() is not None:
        start_powershell()
        await asyncio.sleep(0.5)

    try:
        powershell_proc.stdin.write(command + "\n")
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
        await ctx.send(f"❌ File terlalu besar ({file_size} bytes). Maksimal 8MB.")
        return

    try:
        await ctx.send(f"📤 Mengirim `{filepath}`...", file=discord.File(filepath))
    except Exception as e:
        await ctx.send(f"❌ Gagal kirim file: {e}")

# --- UPLOAD FILE (dari URL atau attachment) ---
@bot.command(name="upload")
async def upload_file(ctx, url: str = None):
    if not hasattr(ctx.bot, 'authorized') or not ctx.bot.authorized:
        return

    target_dir = os.getcwd()  # Bisa diganti ke lokasi tertentu

    # Jika ada attachment
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            if attachment.size > MAX_FILE_SIZE * 2:  # Relaksasi sedikit
                await ctx.send(f"📎 `{attachment.filename}` terlalu besar, dilewati.")
                continue

            save_path = os.path.join(target_dir, attachment.filename)
            try:
                await attachment.save(save_path)
                await ctx.send(f"📥 `{attachment.filename}` berhasil disimpan di `{save_path}`")
            except Exception as e:
                await ctx.send(f"❌ Gagal simpan `{attachment.filename}`: {e}")
        return

    # Jika ada URL
    if url:
        filename = os.path.basename(urlparse(url).path)
        if not filename or '.' not in filename:
            filename = "downloaded_file.bin"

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
        await ctx.send("⚠️ Gunakan: `!upload <url>` atau lampirkan file.")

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

# Jalankan client
if __name__ == "__main__":
    bot.authorized = False
    try:
        bot.run(BOT_TOKEN)
    except Exception as e:
        print(f"[FATAL] {e}")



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
# CHANNEL_ID = 123456789012345678  # Ganti
# PASSWORD = ""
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

#     # powershell_proc = subprocess.Popen(
#     #     ["powershell.exe", "-NoLogo"],
#     #     stdin=subprocess.PIPE,
#     #     stdout=subprocess.PIPE,
#     #     stderr=subprocess.PIPE,
#     #     text=True,
#     #     encoding='utf-8',
#     #     errors='replace',
#     #     bufsize=1,
#     #     cwd=os.getcwd()
#     # )
#     powershell_proc = subprocess.Popen(
#     ["powershell.exe", "-NoLogo", "-ExecutionPolicy", "Bypass", "-Command", "-"],
#     stdin=subprocess.PIPE,
#     stdout=subprocess.PIPE,
#     stderr=subprocess.PIPE,
#     text=True,
#     universal_newlines=True,
#     bufsize=1,
#     cwd=os.getcwd()
#     )





#     # def forward_stream(stream, queue):
#     #     buffer = ""
#     #     for line in iter(stream.readline, ''):
#     #         buffer += line
#     #         # Jika command dir/ls selesai (baris kosong biasanya akhir blok)
#     #         if line.strip() == "" and buffer.strip() != "":
#     #             try:
#     #                 asyncio.run_coroutine_threadsafe(queue.put(f"out:{buffer}"), bot.loop)
#     #             except:
#     #                 break
#     #             buffer = ""
#     #     if buffer.strip():
#     #         asyncio.run_coroutine_threadsafe(queue.put(f"out:{buffer}"), bot.loop)
#     #     stream.close()
#     def forward_stream(stream, queue):
#         for line in iter(stream.readline, ''):
#             if line.strip():
#                 try:
#                     asyncio.run_coroutine_threadsafe(queue.put(f"out:{line}"), bot.loop)
#                 except:
#                     break
#         stream.close()


#     threading.Thread(target=forward_stream, args=(powershell_proc.stdout, powershell_queue), daemon=True).start()
#     threading.Thread(target=forward_stream, args=(powershell_proc.stderr, powershell_queue), daemon=True).start()

# async def read_queue_and_send(channel):
#     while keep_alive:
#         try:
#             block = await asyncio.wait_for(powershell_queue.get(), timeout=1.0)
#             if block.startswith("out:"):
#                 content = block[4:].strip()
#                 if content:
#                     # kirim dalam blok kode utuh
#                     await channel.send(f"```\n{content}\n```")
#         except asyncio.TimeoutError:
#             continue
#         except Exception as e:
#             await channel.send(f"[Error] {e}")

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

#     if command.strip().lower() == "exit":
#         if powershell_proc:
#             try:
#                 powershell_proc.stdin.write("exit\n")
#                 powershell_proc.stdin.flush()
#                 powershell_proc.wait(timeout=3)
#             except:
#                 powershell_proc.kill()
#             powershell_proc = None
#         await ctx.send("🛑 Sesi PowerShell ditutup.")
#         return

#     if not powershell_proc or powershell_proc.poll() is not None:
#         start_powershell()
#         await asyncio.sleep(0.5)

#     try:
#         powershell_proc.stdin.write(command + "\n")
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

# # --- UPLOAD FILE (custom folder) ---
# @bot.command(name="upload")
# async def upload_file(ctx, url: str = None, target_dir: str = None):
#     if not hasattr(ctx.bot, 'authorized') or not ctx.bot.authorized:
#         return

#     if target_dir is None:
#         target_dir = os.getcwd()  # default ke folder script
#     os.makedirs(target_dir, exist_ok=True)

#     # Jika ada attachment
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

#     # Jika ada URL
#     if url:
#         filename = os.path.basename(urlparse(url).path)
#         if not filename or '.' not in filename:
#             filename = "downloaded_file.bin"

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

# # Jalankan client
# if __name__ == "__main__":
#     bot.authorized = False
#     try:
#         bot.run(BOT_TOKEN)
#     except Exception as e:
#         print(f"[FATAL] {e}")
