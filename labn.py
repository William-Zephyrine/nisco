import subprocess

proc = subprocess.Popen(
    ["powershell.exe", "dir"],
    creationflags=0x08000000
)
print(proc)
proc.wait()