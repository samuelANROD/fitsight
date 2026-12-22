import numpy as np

def compute_stats(data):
    #storing values ​​in a dictionary
    return {
        "min": np.nanmin(data), #minimum value
        "max": np.nanmax(data), #maximum value
        "mean": np.nanmean(data), #add them up and divide by the quantity
        "median": np.nanmedian(data), #common median
        "std": np.nanstd(data) #variation of the values ​​for 'median' and 'mean'
    }