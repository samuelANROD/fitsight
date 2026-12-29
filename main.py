from pathlib import Path
import argparse

#src/fits_image
from src.fitsight.fits_image import FitsImage
#src/stats
from src.fitsight.stats import compute_stats
# src/plotting
from src.fitsight.plotting import show_analysis

data_dir = Path("data")

parser = argparse.ArgumentParser(description="Fits image reader")
parser.add_argument("--save", action="store_true", help="save PNG to output/")
parser.add_argument("--cmap", default="gray", help="matplotlib colormap name")
args = parser.parse_args()

output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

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
    # output/<fits name>.png
    
    if args.save:
        png_path = output_dir / f"{files.stem}.png"
    else:    
        png_path = None

    show_analysis(img.data, img.path.name, save_path=png_path, cmap=args.cmap)
    # use python main.py --save for save images
    # use python main.py --cmap color for show images with color
    # Exemple: python main.py --cmap gray --save