"""Shared RGB matrix setup for all display apps."""

import os

if os.getenv("EMULATOR", "false").lower() == "true":
    from RGBMatrixEmulator import RGBMatrix, RGBMatrixOptions, graphics
else:
    from rgbmatrix import RGBMatrix, RGBMatrixOptions, graphics


def create_matrix():
    """Create the configured 128x32 matrix used by this project."""
    options = RGBMatrixOptions()
    options.rows = 32
    options.cols = 128
    options.gpio_slowdown = 4
    options.chain_length = 1
    options.parallel = 1
    options.hardware_mapping = "adafruit-hat"
    return RGBMatrix(options=options)
