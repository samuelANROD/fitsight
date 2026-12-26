from pathlib import Path

#src/fits_image
from src.fitsight.fits_image import FitsImage
#src/stats
from src.fitsight.stats import compute_stats
# src/plotting
from src.fitsight.plotting import show_analysis

data_dir = Path("data")
output_dir = Path("output")
output_dir = Path.mkdir(exists_ok=True)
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

    #src/fits_image
    img = FitsImage(files) #obj 
    print(img)
    print(f"Pixel type: {img.dtype}")
    print("Size:", img.get_keyword("NAXIS1"), img.get_keyword("NAXIS2"), "pixels (width x height)")

    # src/stats
    stats = compute_stats(img.data)

    for stat, value in stats.items():
        print(f"{stat}: {value:.2f}")

    print("")

    # src/plotting -> show analysis 
    # Previously, the two initial plotting functions were located here; now, only the analysis function is needed
    show_analysis(img.data, img.path.name)

    # src/plotting -> show analysis
    # output/<fits name>.png
    png_path = output_dir / f"{files.stem}.png"
    show_analysis(img.data, img.path.name, save_path=png_path)