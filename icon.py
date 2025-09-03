from PIL import Image

img = Image.open("autoi.ico.png")
img.save("icon.ico", format='ICO')
