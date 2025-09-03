# import requests

# def get_lunarcrush_social(symbol):
#     url = f"https://lunarcrush.com/api3/coins?symbol={symbol}"
#     headers = {
#         "User-Agent": "Mozilla/5.0"
#     }

#     try:
#         response = requests.get(url, headers=headers)
#         data = response.json()

#         if not data or "data" not in data or len(data["data"]) == 0:
#             print(f"❌ Data tidak ditemukan untuk {symbol}")
#             return

#         coin = data["data"][0]
#         print(f"📣 Coin: {coin['name']} ({coin['symbol']})")
#         print(f"🔢 AltRank      : {coin.get('alt_rank')}")
#         print(f"🌌 Galaxy Score : {coin.get('galaxy_score')}")
#         print(f"💬 Social Volume: {coin.get('social_volume')}")
#         print("-" * 50)

#     except Exception as e:
#         print(f"❌ Gagal mengambil data untuk {symbol}:", e)

# # Daftar coin yang ingin dicek
# symbols = ["SHIB", "PEPE", "DOGE"]

# for sym in symbols:
#     get_lunarcrush_social(sym)


# import requests

# def fetch_lunarcrush(symbol):
#     url = f"https://lunarcrush.com/api3/coins/{symbol}"
#     headers = {"User-Agent": "Mozilla/5.0"}
#     resp = requests.get(url, headers=headers)
#     if resp.status_code != 200:
#         print(f"Error {resp.status_code} untuk {symbol}")
#         return None
#     data = resp.json().get("data")
#     if not data:
#         print(f"❌ Data tidak ditemukan untuk {symbol}")
#         return None
#     return data

# for sym in ["SHIB", "PEPE", "DOGE"]:
#     coin = fetch_lunarcrush(sym)
#     if coin:
#         print(f"📣 {coin['name']} ({coin['symbol']})")
#         print(f"🔢 AltRank      : {coin.get('alt_rank')}")
#         print(f"🌌 Galaxy Score : {coin.get('galaxy_score')}")
#         print(f"💬 Social Volume: {coin.get('social_volume')}")
#         print(f"🧠 Avg Sentiment: {coin.get('sentiment_average')}")
#         print("-" * 50)

import requests

def fetch_lunarcrush(slug):
    url = f"https://lunarcrush.com/api3/coins/{slug}"
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(url, headers=headers)

    if resp.status_code != 200:
        print(f"Error {resp.status_code} untuk {slug}")
        return None

    data = resp.json().get("data")
    if not data:
        print(f"❌ Data tidak ditemukan untuk {slug}")
        return None

    return data

# Gunakan slug coin, bukan simbol
slugs = ["shiba-inu", "pepe", "dogecoin"]

for slug in slugs:
    coin = fetch_lunarcrush(slug)
    if coin:
        print(f"📣 {coin['name']} ({coin['symbol']})")
        print(f"🔢 AltRank      : {coin.get('alt_rank')}")
        print(f"🌌 Galaxy Score : {coin.get('galaxy_score')}")
        print(f"💬 Social Volume: {coin.get('social_volume')}")
        print(f"🧠 Avg Sentiment: {coin.get('sentiment_average')}")
        print("-" * 50)

