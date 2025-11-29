from PIL import Image

# Open the icon.png we made earlier
img = Image.open("icon.png")

# Save it as a .ico file (multi-size for Windows)
img.save("icon_img.png", sizes=[(256,256), (128,128), (64,64), (48,48), (32,32), (16,16)])

print("icon_img.png created successfully!")

