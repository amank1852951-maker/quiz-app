import os
from PIL import Image

names = [f for f in os.listdir(".") if f.lower().endswith((".png", ".jpg", ".jpeg"))]
src = Image.open(names[0]).convert("RGB")
w, h = src.size
s0 = min(w, h)
left = (w - s0) // 2
top = (h - s0) // 2
src = src.crop((left, top, left + s0, top + s0))

res = "android/app/src/main/res"
legacy = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
fg = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}

for d, s in legacy.items():
    im = src.resize((s, s), Image.LANCZOS)
    im.save(f"{res}/mipmap-{d}/ic_launcher.png")
    im.save(f"{res}/mipmap-{d}/ic_launcher_round.png")

for d, s in fg.items():
    src.resize((s, s), Image.LANCZOS).save(f"{res}/mipmap-{d}/ic_launcher_foreground.png")

print("icons done")
