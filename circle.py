# 

from PIL import Image, ImageDraw

gambar = input("nama file : ")
img = Image.open(gambar)

mask = Image.new("L",img.size)
draw = ImageDraw.Draw(mask)
draw.ellipse((0,0) + img.size, fill=255)

img.putalpha(mask)
img.save("elite.ico", format="ICO",sizes=[(256,256)])