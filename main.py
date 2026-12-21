from pathlib import Path

data_dir = Path("data")
# list for images, using .glob("*.fits")
fits_files = list(data_dir.glob("*.fits"))

# check for dir -> data
if not data_dir.exists():
    raise SystemExit("data/ directory not found")

# check for images in -> data
if not fits_files:
    raise SystemExit("data/ empty")

# loops for images
for files in fits_files:
    print(files.name)
    print(files.stem)
    