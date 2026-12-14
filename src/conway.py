from matrix_setup import create_matrix
import time


import time

import time
import math

class Manager:
  def __init__(self):
    self.matrix = create_matrix()

  def run_test(self):
    canvas = self.matrix.CreateFrameCanvas()
    t = 0
    for x in range(self.matrix.width):
      for y in range(self.matrix.height):

        r = int((math.sin((x + t) * 0.05) + 1) * 127)
        g = int((math.sin((y + t) * 0.05) + 1) * 127)
        b = int((math.sin((x + y + t) * 0.05) + 1) * 127)

        canvas.SetPixel(x, y, r, g, b)

    canvas = self.matrix.SwapOnVSync(canvas)

    while True:
      time.sleep(10)

      # t += 1
      # time.sleep(0.02)

if __name__ == "__main__":
  manager = Manager()
  manager.run_test()
