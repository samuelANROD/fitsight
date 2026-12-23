from pathlib import Path

#src/fits_image
from src.fitsight.fits_image import FitsImage
#src/stats
from src.fitsight.stats import compute_stats
# src/plotting
from src.fitsight.plotting import show_image
from src.fitsight.plotting import show_histogram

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
    print(f"Pixel type: {img.dtype}")
    print("Size:", img.get_keyword("NAXIS1"), img.get_keyword("NAXIS2"), "pixels (width x height)")

    # src/stats
    stats = compute_stats(img.data)

    for stat, value in stats.items():
        print(f"{stat}: {value:.2f}")

    #src/plotting func -> show image
    show_image(img.data, img.path.name) #data, title
    #src/plotting func -> show histogram
    show_histogram(img.data, img.path.name)