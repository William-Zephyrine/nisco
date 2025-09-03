from cryptography.fernet import Fernet



def generate():
    key = Fernet.generate_key()
    with open("key.key","wb") as file:
        file.write(key)
    print("key berhasil di buat")

def loadkey(file_path):
    with open(file_path,"rb") as file:
        key = file.read()
    return key

def encrypt(file):
    fkey = input("Masukkan nama file key : ")
    key = loadkey(fkey)
    ckey = Fernet(key)
    print(f"{ckey} : {file}")
    with open(file,"rb") as fr:
        data = fr.read()
    ensc = ckey.encrypt(data.encode())
    with open(file,"wb") as fw:
        fw.write(ensc)
    print(f"file {file} berhasil di enskripsi")

def decrypt(file):
    key = loadkey()
    ckey = Fernet(key)



active = True
while active:
    print("1. generate key")
    print("2. encrypt")
    print("3. decrypt")
    pilihan = int(input("pilih menu : "))
    if pilihan == 1:
        generate()
    elif pilihan == 2:
        file = input("masukkan nama file : ")
        encrypt(file)
    elif pilihan == 3:
        file = input("masukkan nama file : ")
        decrypt(file)
    else:
        print("pilihlah menu dengan benar")
