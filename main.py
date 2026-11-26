import os

# Entry line: at most 200 characters.
PREFIX = "Quit auditioning for people you don't even like"
MIDDLE = " — the applause never comes, and the mirror stops"
ENDING = " recognizing you."
LINE = PREFIX + MIDDLE + ENDING
MAX_CHARS = 200

if len(LINE) > MAX_CHARS:
    raise ValueError("line exceeds 200 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
