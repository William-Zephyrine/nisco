# from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
# from selenium.webdriver.common.by import By
# from webdriver_manager.chrome import ChromeDriverManager
# import time

# def scrape_lunarcrush(coin_slug):
#     url = f"https://lunarcrush.com/coins/{coin_slug}"

#     # Setup Chrome headless
#     options = Options()
#     options.add_argument('--headless')
#     options.add_argument('--disable-gpu')

#     driver = webdriver.Chrome(ChromeDriverManager().install(), options=options)
#     driver.get(url)
#     time.sleep(5)  # tunggu JavaScript selesai

#     try:
#         name = driver.find_element(By.CSS_SELECTOR, 'div.coin-header__name').text
#         symbol = driver.find_element(By.CSS_SELECTOR, 'div.coin-header__symbol').text
#         alt_rank = driver.find_element(By.XPATH, "//span[text()='AltRank']/../following-sibling::div").text
#         galaxy_score = driver.find_element(By.XPATH, "//span[text()='Galaxy Score']/../following-sibling::div").text
#         social_volume = driver.find_element(By.XPATH, "//span[text()='Social Volume']/../following-sibling::div").text

#         print(f"Coin: {name} ({symbol})")
#         print(f"AltRank      : {alt_rank}")
#         print(f"Galaxy Score : {galaxy_score}")
#         print(f"Social Volume: {social_volume}")
#         print("-" * 40)

#     except Exception as e:
#         print("Gagal scraping data:", e)

#     driver.quit()

# # Contoh: scraping beberapa coin
# coin_slugs = [
#     "shib/shiba-inu",
#     "pepe/pepe",
#     "doge/dogecoin"
# ]

# for slug in coin_slugs:
#     scrape_lunarcrush(slug)

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def scrape_lunarcrush(coin_slug):
    url = f"https://lunarcrush.com/coins/{coin_slug}"

    # Setup Chrome headless
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--log-level=3')  # hilangkan warning

    # Perbaikan: gunakan Service object
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.get(url)
    time.sleep(5)  # tunggu JS selesai render

    try:
        name = driver.find_element(By.CSS_SELECTOR, 'div.coin-header__name').text
        symbol = driver.find_element(By.CSS_SELECTOR, 'div.coin-header__symbol').text
        alt_rank = driver.find_element(By.XPATH, "//span[text()='AltRank']/../following-sibling::div").text
        galaxy_score = driver.find_element(By.XPATH, "//span[text()='Galaxy Score']/../following-sibling::div").text
        social_volume = driver.find_element(By.XPATH, "//span[text()='Social Volume']/../following-sibling::div").text

        print(f"📣 Coin: {name} ({symbol})")
        print(f"🔢 AltRank      : {alt_rank}")
        print(f"🌌 Galaxy Score : {galaxy_score}")
        print(f"💬 Social Volume: {social_volume}")
        print("-" * 50)

    except Exception as e:
        print("❌ Gagal scraping data:", e)

    driver.quit()


# Daftar coin slug dari LunarCrush
coin_slugs = [
    "shib/shiba-inu",
    "pepe/pepe",
    "doge/dogecoin"
]

# Jalankan scraping
for slug in coin_slugs:
    scrape_lunarcrush(slug)
