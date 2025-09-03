# import tkinter as tk
# import winreg 
# import os
# import sys

# def registry():
#     path = os.path.abspath(__file__)
#     key = winreg.OpenKey(winreg.HKEY_CURRENT_USER,r"Software\Microsoft\Winsdows\CurrentVersion\Run",0,winreg.KEY_SET_VALUE)
#     winreg.SetValueEx(key,"Myapp",0,winreg.REG_SZ,f"python {path}")
#     winreg.CloseKey(key)

# def main():
#     registry()
#     root = tk.Tk()
#     root.title("aplikasi otomatis")
#     label = tk.Label(root,text="hello world")
#     label.pack()
#     root.mainloop()
# if __name__ == "__main__":
#     main()

import tkinter as tk
import winreg 
import os
import sys

def add_to_startup():
    path = os.path.abspath(__file__)
    exe_path = f'"{sys.executable}" "{path}"'  # gunakan interpreter aktif
    key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    app_name = "otomatis.py"

    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_ALL_ACCESS) as key:
            try:
                current_value, _ = winreg.QueryValueEx(key, app_name)
                if current_value == exe_path:
                    return  # sudah terdaftar, tidak perlu tulis ulang
            except FileNotFoundError:
                pass  # belum ada, lanjut tulis

        # Buka lagi dengan izin tulis (karena `with` di atas sudah close)
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_SET_VALUE) as key:
            winreg.SetValueEx(key, app_name, 0, winreg.REG_SZ, exe_path)

    except Exception as e:
        print("Gagal menambahkan ke registry:", e)

def main():
    add_to_startup()

    root = tk.Tk()
    root.title("Aplikasi Otomatis")
    label = tk.Label(root, text="Hello World")
    label.pack()
    root.mainloop()

if __name__ == "__main__":
    main()
