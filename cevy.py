# import browser_cookie3

# cj = browser_cookie3.chrome()
# for cookie in cj:
#     print(cookie.domain, cookie.name, cookie.value)



# install dulu: pip install browser-cookie3

import browser_cookie3

def dump_chrome_sessions():
    try:
        # Ambil semua cookies dari Chrome profile default
        cj = browser_cookie3.chrome()

        print("=== Semua Session/Cookies dari Chrome ===")
        for cookie in cj:
            print(f"Domain : {cookie.domain}")
            print(f"Name   : {cookie.name}")
            print(f"Value  : {cookie.value}")
            print(f"Path   : {cookie.path}")
            print(f"Secure : {cookie.secure}")
            print(f"Expiry : {cookie.expires}")
            print("-" * 40)

    except Exception as e:
        print("Gagal mengambil cookies:", e)


if __name__ == "__main__":
    dump_chrome_sessions()
