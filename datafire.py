import firebase_admin
from firebase_admin import credentials, db

# Ganti path ini ke file JSON kamu
cred = credentials.Certificate("credentials.json")

# Ganti URL ini ke Firebase Realtime Database URL kamu
firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://datakey-162f4-default-rtdb.asia-southeast1.firebasedatabase.app/'
})

# Ambil data dari path tertentu (misal 'users')
ref = db.reference('keylogger')
data = ref.get()

# Tampilkan hasil
print("Data dari Firebase:")
print(data)
