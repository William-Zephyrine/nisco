import requests

url = "https://api.coingecko.com/api/v3/search/trending"
res = requests.get(url)

if res.status_code == 200:
    data = res.json()
    print("🔥 Coin Trending di CoinGecko:")
    for item in data["coins"]:
        coin = item["item"]
        print(f"- {coin['name']} ({coin['symbol']}) | Rank: {coin['market_cap_rank']}")
else:
    print("Gagal mengambil data trending:", res.status_code)
