# fitsight

**fitsight** is a lightweight Python tool for reading, inspecting, and analyzing astronomical images stored in the FITS (Flexible Image Transport System) format, built on top of [Astropy](https://www.astropy.org/).

This is an educational project focused on exploring the FITS format and learning how to work with astronomical data in Python. Its purpose is to provide a practical introduction to scientific image processing, developing each feature step by step rather than replacing established astronomical software.

## Features

The project aims to provide the following functionality:

- **FITS file inspection:** Open FITS files and list their Header/Data Units (HDUs).
- **Header information:** Display metadata and relevant information stored in FITS headers.
- **Image properties:** Report image dimensions, array shape, and data type.
- **Image visualization:** Display astronomical images using Matplotlib, with different intensity scaling methods:
  - Linear
  - ZScale
  - Percentile
- **Pixel statistics:** Calculate basic statistical properties, including mean, median, minimum, maximum, and standard deviation.
- **Histograms:** Generate histograms to visualize pixel value distributions.

## Project Structure

```text
fitsight/
├── src/
│   └── fitsight/
│       ├── fits_image.py   # FITS image handling
│       ├── stats.py        # Pixel statistics
│       └── plotting.py     # Image and histogram visualization
├── data/                   # Local FITS files (not tracked)
├── main.py                 # Application entry point
├── requirements.txt
├── LICENSE
└── README.md
```

## Requirements

- Python 3
- [Astropy](https://www.astropy.org/)
- [NumPy](https://numpy.org/)
- [Matplotlib](https://matplotlib.org/)

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Place your FITS files inside the `data/` directory.
2. Run the application:

```bash
python main.py
```

## Project Status

**Early Development**

fitsight is currently under development. Features, structure, and implementation may change as the project evolves and new concepts are explored.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
