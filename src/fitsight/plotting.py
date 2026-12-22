import matplotlib.pyplot as plt
from astropy.visualization import ZScaleInterval

def show_image(data, title):
    if data.ndim == 3: #number of dimensions
        data = data[0]
        
    vmin, vmax = ZScaleInterval().get_limits(data) # I’m doing this because very bright stars can make the rest look dark.

    plt.imshow(data, cmap='inferno', origin='lower',
                vmin=vmin, vmax=vmax)

    plt.colorbar()
    plt.title(title)
    plt.show()
