import tkinter as tk
import winreg
import os
import sys

def add_to_startup():
    path = os.path.abspath(__file__)
    exe_path = f'"{sys.executable}" "{path}"'
    key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
    app_name = "Animasinoico"

    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_ALL_ACCESS) as key:
            try:
                current_value, _ = winreg.QueryValueEx(key, app_name)
                if current_value == exe_path:
                    return
            except FileNotFoundError:
                pass
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_SET_VALUE) as key:
            winreg.SetValueEx(key, app_name, 0, winreg.REG_SZ, exe_path)
    except Exception as e:
        print("Gagal menambahkan ke registry:", e)

def animate_ball():
    global ball_x, ball_dx

    ball_x += ball_dx
    if ball_x > 400 or ball_x < 0:
        ball_dx = -ball_dx

    canvas.coords(ball, ball_x, 80, ball_x + 40, 120)
    root.after(20, animate_ball)

def main():
    global root, canvas, ball, ball_x, ball_dx

    add_to_startup()

    root = tk.Tk()
    root.title("Animasi Gambar Bergerak")
    root.geometry("500x200")
    root.resizable(False, False)

    canvas = tk.Canvas(root, bg="white", width=500, height=200)
    canvas.pack()

    # Gambar bola pertama kali
    ball_x = 0
    ball_dx = 4
    ball = canvas.create_oval(ball_x, 80, ball_x + 40, 120, fill="red", outline="black")

    animate_ball()
    root.mainloop()

if __name__ == "__main__":
    main()
