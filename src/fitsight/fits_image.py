from pathlib import Path
from astropy.io import fits

# __init__ reads the file once and stores the header and data. The other methods simply answer questions about what has been stored.

class FitsImage:

    def __init__(self, path):    
        self.path = Path(path)

        # read the file and close it
        with fits.open(self.path) as hdul:
            self.header = hdul[0].header
            self.data = hdul[0].data.copy()

    @property
    # image size as (rows, columns), i.e. (y, x)
    def shape(self):
        return self.data.shape
    
    @property
    # pixel type, e.g. int16 or float32 (matches BITPIX)
    def dtype(self):
        return self.data.dtype 

    def get_keyword(self, key):
        # value of a header keyword, or None if it is missing
        return self.header.get(key)

    def __repr__(self):
        # what print(img) shows; useful for debugging
        return f"FitsImage('{self.path.name}', shape={self.shape})"