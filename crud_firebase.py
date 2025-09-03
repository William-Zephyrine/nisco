from firebase import firebase

# Ganti dengan URL Realtime Database milikmu
firebase_url = 'https://your-project-id.firebaseio.com/'

firebase_app = firebase.FirebaseApplication(firebase_url, None)

# CREATE
def create_user(uid, name, age):
    data = {"name": name, "age": age}
    result = firebase_app.put('/users', uid, data)
    print(f"[CREATE] User '{uid}' berhasil ditambahkan.")

# READ
def read_users():
    users = firebase_app.get('/users', None)
    print("[READ] Data user saat ini:")
    if users:
        for uid, info in users.items():
            print(f"{uid}: {info}")
    else:
        print("Belum ada data.")

# UPDATE
def update_user(uid, name=None, age=None):
    user = firebase_app.get(f'/users/{uid}', None)
    if not user:
        print(f"[UPDATE] User '{uid}' tidak ditemukan.")
        return

    if name: user['name'] = name
    if age: user['age'] = age

    firebase_app.put('/users', uid, user)
    print(f"[UPDATE] User '{uid}' berhasil diperbarui.")

# DELETE
def delete_user(uid):
    result = firebase_app.delete('/users', uid)
    print(f"[DELETE] User '{uid}' berhasil dihapus.")

# ========================
# Contoh Pemakaian
# ========================

if __name__ == "__main__":
    # Tambahkan user
    create_user("user1", "Alice", 21)
    create_user("user2", "Bob", 25)

    # Tampilkan semua user
    read_users()

    # Update user
    update_user("user2", age=26)

    # Tampilkan lagi setelah update
    read_users()

    # Hapus user
    delete_user("user1")

    # Tampilkan lagi setelah delete
    read_users()
