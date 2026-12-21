from pathlib import Path
from src.fitsight.fits_image import FitsImage

data_dir = Path("data")
# list for images, using .glob("*.fits")
fits_files = list(data_dir.glob("*.fits"))

# check for images in -> data
if not fits_files:
    raise SystemExit("data/ empty")

# check for dir -> data
if not data_dir.exists():
    raise SystemExit("data/ directory not found")

# loops for images
for files in fits_files:
    img = FitsImage(files)
    print(img)
    print(img.dtype)
    print(img.get_keyword("NAXIS1"), img.get_keyword("NAXIS2"))