from pathlib import Path
from src.fitsight.fits_image import FitsImage
from src.fitsight.stats import compute_stats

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

    #src/fits_image
    img = FitsImage(files) #obj 
    print(img)
    print(img.dtype)
    print(img.get_keyword("NAXIS1"), img.get_keyword("NAXIS2"))

    # src/stats
    stats = compute_stats(img.data)
    
    for stat, value in stats.items():
        print(f"{stat}: {value:.2f}")