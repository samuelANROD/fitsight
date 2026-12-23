import matplotlib.pyplot as plt
from astropy.visualization import ZScaleInterval

def show_image(ax, data, title):
    if data.ndim == 3: # number of dimensions
        data = data[0]
        
    vmin, vmax = ZScaleInterval().get_limits(data) # I’m doing this because very bright stars can make the rest look dark.

    im = ax.imshow(data, cmap='cubehelix', origin='lower', # adding color and image direction
                vmin=vmin, vmax=vmax)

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
def show_analysis(data, title):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    show_image(ax1, data, title)
    show_histogram(ax2, data, title)

    plt.tight_layout()
    plt.show()
