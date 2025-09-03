# import firebase_admin
# from firebase_admin import credentials, db

# # Load file kredensial dari Firebase
# cred = credentials.Certificate("credentials.json")
# firebase_admin.initialize_app(cred, {
#     'databaseURL': 'https://datakey-162f4-default-rtdb.asia-southeast1.firebasedatabase.app'
# })

# # Ambil data dari path tertentu
# ref = db.reference('keylogger')
# data = ref.get()

# print(data)


# import firebase_admin
# from firebase_admin import credentials, db
# from tabulate import tabulate  # pip install tabulate

# # Load file kredensial dari Firebase
# cred = credentials.Certificate("credentials.json")
# firebase_admin.initialize_app(cred, {
#     'databaseURL': 'https://datakey-162f4-default-rtdb.asia-southeast1.firebasedatabase.app'
# })

# # Ambil data dari path tertentu
# ref = db.reference('keylogger')
# data = ref.get()

# if data:
#     table = []
#     for key_id, info in data.items():
#         table.append([
#             key_id,
#             info.get('hostname', ''),
#             info.get('ip', ''),
#             info.get('key', ''),
#             info.get('timestamp', ''),
#             info.get('user', '')
#         ])

#     headers = ["ID", "Hostname", "IP", "Key", "Timestamp", "User"]
#     print(tabulate(table, headers=headers, tablefmt="grid"))
# else:
#     print("Tidak ada data ditemukan.")


import firebase_admin
from firebase_admin import credentials, db
from tabulate import tabulate  # pip install tabulate

def shorten(text, max_len=50):
    """Potong teks panjang dan rapikan spasi"""
    if not text:
        return ""
    # Hapus spasi berlebihan
    cleaned = " ".join(text.split())
    return cleaned if len(cleaned) <= max_len else cleaned[:max_len] + "..."

# Load file kredensial dari Firebase
cred = credentials.Certificate("credentials.json")
firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://datakey-162f4-default-rtdb.asia-southeast1.firebasedatabase.app'
})

# Ambil data dari path tertentu
ref = db.reference('keylogger')
data = ref.get()

if data:
    table = []
    for key_id, info in data.items():
        table.append([
            key_id,
            info.get('hostname', ''),
            info.get('ip', ''),
            shorten(info.get('key', '')),  # potong dan rapikan
            info.get('timestamp', ''),
            info.get('user', '')
        ])

    headers = ["ID", "Hostname", "IP", "Key", "Timestamp", "User"]
    print(tabulate(table, headers=headers, tablefmt="grid"))
else:
    print("Tidak ada data ditemukan.")
