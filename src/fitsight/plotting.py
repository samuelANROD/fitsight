import matplotlib.pyplot as plt
from astropy.visualization import ZScaleInterval, ImageNormalize, AsinhStretch

def show_image(ax, data, title, cmap="gray_r"): # parameter for color
    if data.ndim == 3: # number of dimensions
        data = data[0]
        
    norm = ImageNormalize(data, interval=ZScaleInterval(), stretch=AsinhStretch())
   # norm replaces vmin/vmax: ZScale sets the limits, asinh brightens faint details

    im = ax.imshow(data, cmap=cmap, origin='lower', norm = norm)
    # I replaced vmax and vmin with norm
    # Their function was to improve visualization
    # `norm` does the same thing, but it imports directly from `astropy`

    plt.colorbar(im, ax=ax)
    ax.set_title(title) # title image

def show_histogram(ax, data, title):
    if data.ndim == 3: # number of dimensions
        data = data[0]

    # log scale keeps the few bright pixels visible
    ax.hist(data.ravel(), bins=100, log=True) # flatten the 2D image to 1D

    ax.set_title(f"Histogram:  {title}") # title 
    ax.set_xlabel("Pixel value")
    ax.set_ylabel("Number of pixels")

#function to display the image and the histogram together
def show_analysis(data, title, cmap="gray_r", save_path=None):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    show_image(ax1, data, title, cmap)
    show_histogram(ax2, data, title)

    plt.tight_layout()
    if save_path is not None:
        fig.savefig(save_path, dpi=150)
        
    plt.show()
