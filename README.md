fitsight
========

A small tool for reading and inspecting astronomical images stored in
the FITS format, written in Python on top of Astropy.

This is a learning project. It is not meant to replace established
tools; it exists so I can understand how FITS files work and how to
handle scientific data in Python, one piece at a time.

What it does (or will do):

 - open .fits files and list their HDUs
 - print header information
 - report image dimensions and data type
 - display images with matplotlib (linear, zscale, percentile)
 - compute basic pixel statistics (mean, median, min, max, std)
 - plot pixel value histograms

Layout:

  src/fitsight/fits_image.py   the FitsImage class
  src/fitsight/stats.py        pixel statistics
  src/fitsight/plotting.py     image and histogram plots
  main.py                      entry point
  data/                        local FITS files (not tracked)

Requirements:

  Python 3, astropy, numpy, matplotlib

  pip install -r requirements.txt

Usage:

  Put your FITS files in data/ and run

  python main.py

Status:

  Early development. Things will change.

License:

  MIT. See LICENSE.
