# # ai_server_ws.py
# import asyncio
# import websockets
# import json
# from transformers import GPT2LMHeadModel, GPT2Tokenizer
# import torch

# # Load GPT-2 lokal
# tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
# model = GPT2LMHeadModel.from_pretrained("gpt2")
# model.eval()

# # Fungsi untuk generate balasan
# def generate_reply(prompt, max_length=100):
#     input_ids = tokenizer.encode(prompt, return_tensors='pt')
#     with torch.no_grad():
#         output = model.generate(
#             input_ids,
#             max_length=max_length,
#             pad_token_id=tokenizer.eos_token_id,
#             do_sample=True,
#             top_k=50,
#             top_p=0.95
#         )
#     reply = tokenizer.decode(output[0], skip_special_tokens=True)
#     return reply[len(prompt):].strip()

# # WebSocket Server
# connected_clients = set()

# async def handle_connection(websocket, path):
#     connected_clients.add(websocket)
#     try:
#         async for message in websocket:
#             data = json.loads(message)
#             user_msg = data.get("message")

#             ai_reply = generate_reply(user_msg)

#             await websocket.send(json.dumps({"reply": ai_reply}))
#     except websockets.exceptions.ConnectionClosed:
#         pass
#     finally:
#         connected_clients.remove(websocket)

# start_server = websockets.serve(handle_connection, "0.0.0.0", 8765)

# asyncio.get_event_loop().run_until_complete(start_server)
# print("AI WebSocket server running with GPT-2 offline")
# asyncio.get_event_loop().run_forever()
# import asyncio
# import websockets
# import json
# from transformers import GPT2LMHeadModel, GPT2Tokenizer
# import torch

# # Load GPT-2 lokal
# tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
# model = GPT2LMHeadModel.from_pretrained("gpt2")
# model.eval()

# def generate_reply(prompt, max_length=100):
#     input_ids = tokenizer.encode(prompt, return_tensors='pt')
#     with torch.no_grad():
#         output = model.generate(
#             input_ids,
#             max_length=max_length,
#             pad_token_id=tokenizer.eos_token_id,
#             do_sample=True,
#             top_k=50,
#             top_p=0.95
#         )
#     reply = tokenizer.decode(output[0], skip_special_tokens=True)
#     return reply[len(prompt):].strip()

# async def handle_connection(websocket, path):
#     async for message in websocket:
#         data = json.loads(message)
#         user_msg = data.get("message", "")
#         ai_reply = generate_reply(user_msg)
#         await websocket.send(json.dumps({"reply": ai_reply}))

# async def main():
#     async with websockets.serve(handle_connection, "0.0.0.0", 8765):
#         print("✅ AI WebSocket server running on ws://localhost:8765")
#         await asyncio.Future()  # keep running

# if __name__ == "__main__":
#     asyncio.run(main())

# import asyncio
# import websockets
# import json
# from transformers import GPT2LMHeadModel, GPT2Tokenizer
# import torch

# # ✅ Load GPT-2 lokal
# print("Loading GPT-2 model...")
# tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
# model = GPT2LMHeadModel.from_pretrained("gpt2")
# model.eval()
# print("✅ Model loaded.")

# # ✅ Fungsi untuk generate jawaban dari prompt user
# def generate_reply(prompt, max_length=100):
#     input_ids = tokenizer.encode(prompt, return_tensors='pt')
#     with torch.no_grad():
#         output = model.generate(
#             input_ids,
#             max_length=max_length,
#             pad_token_id=tokenizer.eos_token_id,
#             do_sample=True,
#             top_k=50,
#             top_p=0.95
#         )
#     reply = tokenizer.decode(output[0], skip_special_tokens=True)
#     return reply[len(prompt):].strip() or "(Saya tidak yakin harus berkata apa.)"

# # ✅ Handler WebSocket
# async def handle_connection(websocket, path):
#     async for message in websocket:
#         try:
#             data = json.loads(message)
#             user_msg = data.get("message", "")
#             print(f"[PY] Received: {user_msg}")

#             ai_reply = generate_reply(user_msg)
#             print(f"[PY] Replying: {ai_reply}")

#             await websocket.send(json.dumps({"reply": ai_reply}))
#         except Exception as e:
#             print(f"[PY] Error: {e}")
#             await websocket.send(json.dumps({"reply": "(Maaf, terjadi kesalahan di server AI)"}))

# # ✅ Fungsi utama untuk menjalankan server
# async def main():
#     async with websockets.serve(handle_connection, "0.0.0.0", 8765):
#         print("✅ AI WebSocket server running on ws://localhost:8765")
#         await asyncio.Future()  # run forever

# if __name__ == "__main__":
#     asyncio.run(main())

# import asyncio
# import websockets
# import json
# from transformers import GPT2LMHeadModel, GPT2Tokenizer
# import torch

# # ✅ Load GPT-2 lokal
# print("Loading GPT-2 model...")
# tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
# model = GPT2LMHeadModel.from_pretrained("gpt2")
# model.eval()
# print("✅ Model loaded.")

# # ✅ Fungsi untuk generate balasan
# def generate_reply(prompt, max_length=100):
#     input_ids = tokenizer.encode(prompt, return_tensors='pt')
#     with torch.no_grad():
#         output = model.generate(
#             input_ids,
#             max_length=max_length,
#             pad_token_id=tokenizer.eos_token_id,
#             do_sample=True,
#             top_k=50,
#             top_p=0.95
#         )
#     reply = tokenizer.decode(output[0], skip_special_tokens=True)
#     return reply[len(prompt):].strip() or "(Saya tidak yakin harus berkata apa.)"

# # ✅ FUNGSI WAJIB menerima 2 argumen: websocket dan path
# async def handle_connection(websocket, path):
#     async for message in websocket:
#         try:
#             data = json.loads(message)
#             user_msg = data.get("message", "")
#             print(f"[PY] Received: {user_msg}")

#             ai_reply = generate_reply(user_msg)
#             print(f"[PY] Replying: {ai_reply}")

#             await websocket.send(json.dumps({"reply": ai_reply}))
#         except Exception as e:
#             print(f"[PY] Error: {e}")
#             await websocket.send(json.dumps({"reply": "(Maaf, terjadi kesalahan di server AI)"}))

# # ✅ Fungsi utama untuk menjalankan server (Python ≥3.10)
# async def main():
#     async with websockets.serve(handle_connection, "0.0.0.0", 8765):
#         print("✅ AI WebSocket server running on ws://localhost:8765")
#         await asyncio.Future()  # run forever

# if __name__ == "__main__":
#     asyncio.run(main())

import asyncio
import websockets
import json
from transformers import GPT2LMHeadModel, GPT2Tokenizer
import torch

# ✅ Load GPT-2 lokal
print("Loading GPT-2 model...")
tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
model = GPT2LMHeadModel.from_pretrained("gpt2")
model.eval()
print("✅ Model loaded.")

# ✅ Fungsi untuk generate balasan dari GPT-2
def generate_reply(prompt, max_length=100):
    input_ids = tokenizer.encode(prompt, return_tensors='pt')
    with torch.no_grad():
        output = model.generate(
            input_ids,
            max_length=max_length,
            pad_token_id=tokenizer.eos_token_id,
            do_sample=True,
            top_k=50,
            top_p=0.95
        )
    reply = tokenizer.decode(output[0], skip_special_tokens=True)
    return reply[len(prompt):].strip() or "(Saya tidak yakin harus berkata apa.)"

# ✅ Handler koneksi WebSocket — hanya 1 argumen!
async def handle_connection(websocket):
    async for message in websocket:
        try:
            data = json.loads(message)
            user_msg = data.get("message", "")
            print(f"[PY] Received: {user_msg}")

            ai_reply = generate_reply(user_msg)
            print(f"[PY] Replying: {ai_reply}")

            await websocket.send(json.dumps({"reply": ai_reply}))
        except Exception as e:
            print(f"[PY] Error: {e}")
            await websocket.send(json.dumps({"reply": "(Maaf, terjadi kesalahan di server AI)"}))

# ✅ Fungsi utama menjalankan server
async def main():
    async with websockets.serve(handle_connection, "0.0.0.0", 8765):
        print("✅ AI WebSocket server running on ws://localhost:8765")
        await asyncio.Future()  # keep server running

if __name__ == "__main__":
    asyncio.run(main())

