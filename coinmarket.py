# import requests

# # 🔑 Ganti dengan API key kamu
# API_KEY = "403bd386-311a-49ec-823b-4fcced182b30"

# headers = {
#     "Accepts": "application/json",
#     "X-CMC_PRO_API_KEY": API_KEY,
# }

# # Fungsi untuk ambil ID coin trending
# def get_top_coin_ids(limit=10):
#     url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest"
#     params = {
#         "start": "1",
#         "limit": str(limit),
#         "convert": "USD,IDR"
#     }
#     response = requests.get(url, headers=headers, params=params)
#     if response.status_code != 200:
#         print("Gagal mengambil data:", response.text)
#         return []
#     data = response.json()["data"]
#     return data  # langsung data lengkap coin


# # Fungsi untuk ambil detail coin berdasarkan ID
# def get_coin_details(ids):
#     url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/quotes/latest"
#     params = {
#         "id": ",".join(map(str, ids)),
#         "convert": "USD,IDR"
#     }
#     response = requests.get(url, headers=headers)
#     if response.status_code != 200:
#         print("Gagal mengambil data coin:", response.text)
#         return {}
#     return response.json()["data"]

# # Fungsi utama
# def show_coin_data():
#     coins = get_top_coin_ids()
#     if not coins:
#         print("Tidak ada data coin ditemukan.")
#         return

#     print("="*120)
#     print("{:<20} {:<8} {:>12} {:>12} {:>10} {:>15} {:>15} {:>6}".format(
#         "Nama Coin", "Symbol", "Harga (USD)", "Harga (IDR)", "%24h", "Volume 24h", "Market Cap", "Rank"
#     ))
#     print("="*120)

#     for coin in coins:
#         usd = coin["quote"]["USD"]
#         idr = coin["quote"]["IDR"]

#         print("{:<20} {:<8} {:>12.6f} {:>12,.0f} {:>10.2f} {:>15,.0f} {:>15,.0f} {:>6}".format(
#             coin["name"],
#             coin["symbol"],
#             usd["price"],
#             idr["price"],
#             usd["percent_change_24h"],
#             usd["volume_24h"],
#             usd["market_cap"],
#             coin["cmc_rank"]
#         ))


# # Jalankan
# if __name__ == "__main__":
#     show_coin_data()


import requests

API_KEY = "403bd386-311a-49ec-823b-4fcced182b30"

headers = {
    "Accepts": "application/json",
    "X-CMC_PRO_API_KEY": API_KEY,
}

def get_top_coins(limit=10):
    url = "https://pro-api.coinmarketcap.com/v1/cryptocurrency/listings/latest"
    params = {
        "start": "1",
        "limit": str(limit),
        "convert": "USD"  # hanya USD
    }
    response = requests.get(url, headers=headers, params=params)
    if response.status_code != 200:
        print("Gagal mengambil data:", response.text)
        return []
    return response.json()["data"]

def show_coin_data():
    coins = get_top_coins()
    if not coins:
        print("Tidak ada data coin ditemukan.")
        return

    # Ambil nilai tukar USD ke IDR berdasarkan Bitcoin
    btc_usd = coins[0]["quote"]["USD"]["price"]
    btc_idr = 948_000_000  # misalnya harga BTC saat ini Rp 948 juta
    usd_to_idr = btc_idr / btc_usd

    print("="*120)
    print("{:<20} {:<8} {:>12} {:>12} {:>10} {:>15} {:>15} {:>6}".format(
        "Nama Coin", "Symbol", "Harga (USD)", "Harga (IDR)", "%24h", "Volume 24h", "Market Cap", "Rank"
    ))
    print("="*120)

    for coin in coins:
        usd = coin["quote"]["USD"]
        price_usd = usd["price"]
        price_idr = price_usd * usd_to_idr

        print("{:<20} {:<8} {:>12.6f} {:>12,.0f} {:>10.2f} {:>15,.0f} {:>15,.0f} {:>6}".format(
            coin["name"],
            coin["symbol"],
            price_usd,
            price_idr,
            usd["percent_change_24h"],
            usd["volume_24h"],
            usd["market_cap"],
            coin["cmc_rank"]
        ))

if __name__ == "__main__":
    show_coin_data()

