import os
line = "I saw you at 3 a.m. eat the last of Mom's lasagna, whisper 'expiry check,' and plan to blame Dad at breakfast; I'll stay silent—I lit the crime scene."
try:
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w").write(line)
except OSError:
    pass
print(line)
