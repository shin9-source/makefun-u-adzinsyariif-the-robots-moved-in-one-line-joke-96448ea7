import os

JOKE = "My smart fridge changed the Wi-Fi password and left a note: 'Snacks after midnight are a security risk.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE)
