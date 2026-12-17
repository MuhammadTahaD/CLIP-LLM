from pathlib import Path

folder = Path("data/cat")          # run this from the repo root

# Put the exact file names of your 4 tricky images here
PUPPY = "kitten.jpg"           # becomes dog_17.jpg
HIDDEN = "facing away.jpg"  # becomes dog_18.jpg
LOW_LIGHT = "low_light.jpg"   # becomes dog_19.jpg
FAR = "curled.jpg"               # becomes dog_20.jpg

tricky = [PUPPY, HIDDEN, LOW_LIGHT, FAR]

files = sorted(p for p in folder.iterdir() if p.suffix.lower() in {".jpg", ".jpeg"})
normal = [p for p in files if p.name not in tricky]
assert len(normal) == 16, f"Expected 16 normal images, found {len(normal)}"

ordered = normal + [folder / name for name in tricky]

# Step 1: move to temporary names (avoids name clashes)
temp = []
for i, p in enumerate(ordered, start=1):
    t = folder / f"tmp_{i:02d}.jpg"
    p.rename(t)
    temp.append((p.name, t, i))

# Step 2: give the final names and print the old -> new list
for old_name, t, i in temp:
    new = folder / f"cat_{i:02d}.jpg"
    t.rename(new)
    print(f"{old_name}  ->  {new.name}")