import tkinter as tk
import os
import sys
import ctypes
import subprocess

def admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def auto():
    name_task = "tkinter"
    path = os.path.abspath(sys.argv[0])
    python = sys.executable
    command = f'schtasks /create /tn "{name_task}" /tr "{python} {path}" /sc onstart /f'
    subprocess.run(command,shell=True)


def main():
    try:
        if not admin():
            ctypes.windll.shell32.ShellExecuteW(None,"runas",sys.executable," ".join(sys.argv),None,1)
            sys.exit()
        auto()
        print("aplikasi telah berhasil di tambahkan ke task scheduler")
    except subprocess.CalledProcessError as e:
        print(f"gagal menambahkan aplikasi ke task scheduler : {e}")
    root = tk.Tk()
    root.title("auto - py")
    label = tk.Label(root,text="William Minerva")
    label.pack()
    root.mainloop()

if __name__ == "__main__":
    main()