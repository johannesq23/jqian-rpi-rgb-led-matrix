import os
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import time


if os.getenv("EMULATOR", "false") == "true":
  from RGBMatrixEmulator import RGBMatrix, RGBMatrixOptions, graphics
else:
  from rgbmatrix import RGBMatrix, RGBMatrixOptions, graphics

ASSETS_DIR = Path(__file__).resolve().parent / "assets"

class TextManager:
  def __init__(self):
    options = RGBMatrixOptions()
    options.rows = 32
    options.cols = 128
    options.gpio_slowdown = 4
    options.chain_length = 1
    options.parallel = 1
    options.hardware_mapping = "adafruit-hat"

    self.matrix = RGBMatrix(options=options)
    self.text_font = graphics.Font()
    self.text_font.LoadFont("../rpi-rgb-led-matrix-master/fonts/helvR12.bdf")

  def run(self, image_path=ASSETS_DIR / "tony2.png"):
    canvas = self.matrix.CreateFrameCanvas()
    canvas.Fill(0, 0, 0)

    image = Image.open(image_path).convert("RGB")
    image.thumbnail((128, 32), Image.Resampling.LANCZOS)
    x = (128 - image.width) // 2
    y = (32 - image.height) // 2
    canvas.SetImage(image, x, y)

    while True:
      canvas = self.matrix.SwapOnVSync(canvas)
      time.sleep(10)

manager = TextManager()
manager.run()




  
