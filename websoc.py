import asyncio
import websockets
import json



async def text():
    print("hallow world")

async def handle(websoc):
    async for msg in websoc:
        print(f"pesan {msg}")
        reply = input("Masukkan pesan : ")
        # await websoc.send(json.dumps({"balasan":reply}))
        await websoc.send(reply)

async def main():
    host = "0.0.0.0"
    port = 8080
    async with websockets.serve(handle,host,port):
        print(f"Server Berjalan di {host} : {port}")
        await asyncio.Future()
        

if __name__ == "__main__" :
    asyncio.run(main())