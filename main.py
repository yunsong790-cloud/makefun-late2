import os

# entry for make.fun revised after reading it back
ENTRY = "I'm late because my phone said 8:59 and the lift clock said 9:07, and I trusted the lift — that's the kind of person you're keeping around."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
