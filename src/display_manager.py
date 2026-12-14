from mta.constants import Direction
from mta.transit import TransitApp
from matrix_setup import create_matrix
from types import SimpleNamespace
import time

subways_to_display = [
  [("4", Direction.NORTH), ("5", Direction.NORTH)],
  [("2", Direction.NORTH), ("3", Direction.NORTH)],
  [("A", Direction.NORTH), ("C", Direction.NORTH)],
  [("J", Direction.NORTH),],
]
cutoffs = [7, 5, 5, 7]

matrix = create_matrix()
context = SimpleNamespace(matrix=matrix)
app = TransitApp("229", subways_to_display, cutoffs)
app.on_enter(context)
canvas = matrix.CreateFrameCanvas()
last_frame = time.monotonic()

while True:
  now = time.monotonic()
  app.update(context, now - last_frame)
  last_frame = now
  app.render(context, canvas)
  canvas = matrix.SwapOnVSync(canvas)
  time.sleep(max(0.05 - (time.monotonic() - now), 0))
