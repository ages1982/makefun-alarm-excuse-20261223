import os
ENTRY = 'I did ring—in my dreams at 6:59; you trained me for years that snooze means love, so I hit it on myself and let us both oversleep.'
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
print(ENTRY)
# v2: final after draft review against the brief (one funny line <=160 chars, alarm clock's own voice excuse, guilty clock that hit snooze on itself, sharp twist); 130 characters, within the 160-character gate.
