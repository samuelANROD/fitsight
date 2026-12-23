import matplotlib.pyplot as plt
from astropy.visualization import ZScaleInterval

def show_image(data, title):
    if data.ndim == 3: # number of dimensions
        data = data[0]
        
    vmin, vmax = ZScaleInterval().get_limits(data) # I’m doing this because very bright stars can make the rest look dark.

    plt.imshow(data, cmap='inferno', origin='lower', # adding color and image direction
                vmin=vmin, vmax=vmax)

    plt.colorbar()
    plt.title(title) # title image

    plt.show()

def show_histogram(data, title):
    if data.ndim == 3: # number of dimensions
        data = data[0]

    # log scale keeps the few bright pixels visible
    plt.hist(data.ravel(), bins=100, log=True) # flatten the 2D image to 1D

    plt.title(f"Histogram:  {title}") # title 
    plt.xlabel("Pixel value")
    plt.ylabel("Number of pixels")

    plt.show()