import requests

def get_ip_location(ip_address):
    try:
        url = f"https://ipinfo.io/{ip_address}/json"
        response = requests.get(url)
        data = response.json()

        print(f"\n📍 Informasi Lokasi untuk IP: {ip_address}")
        print(f"  ➤ Kota       : {data.get('city')}")
        print(f"  ➤ Provinsi   : {data.get('region')}")
        print(f"  ➤ Negara     : {data.get('country')}")
        print(f"  ➤ Lokasi     : {data.get('loc')}")  # Latitude,Longitude
        print(f"  ➤ ISP        : {data.get('org')}")
        print(f"  ➤ Timezone   : {data.get('timezone')}")
    except Exception as e:
        print("Gagal mengambil data lokasi:", e)

# Contoh penggunaan:
ip = input("Masukkan alamat IP: ")
get_ip_location(ip)
