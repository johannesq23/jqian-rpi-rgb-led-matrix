import os
import time
from mta.transit_client import TransitClient
import threading
from mta.constants import FINAL_STOPS, LINE_LOGOS

if os.getenv("EMULATOR", "false") == "true":
  from RGBMatrixEmulator import RGBMatrix, RGBMatrixOptions, graphics
else:
  from rgbmatrix import RGBMatrix, RGBMatrixOptions, graphics

BLACK = graphics.Color(0, 0, 0)

class Row:
  def __init__(self, canvas, text_font, top, width, height, stop_info):
    self.text_font = text_font
    self.y_pos = 16 if top else 32
    self.width = width
    self.height = height
    self.text_start_x = 16 - self.text_offset
    self.text_x_pos = self.text_start_x
    self.first_disp = True
    self.first_disp_time = time.monotonic()
    self.scroll_started_at = None
    self.scroll_speed = 20  # pixels per second

    line_id, direction, time_to_arrival = stop_info
    self.first_time_mins  = Row.format_time(time_to_arrival)
    self.final_stop = FINAL_STOPS[line_id][direction]
    self.logo = LINE_LOGOS[line_id]

    self.text_width = graphics.DrawText(canvas, self.text_font, 0, 0, graphics.Color(0,0,0), self.final_stop)
    self.time_width = graphics.DrawText(canvas, self.text_font, 0, 0, graphics.Color(0,0,0), self.first_time_mins)
    self.time_width += 2
    self.scroll = (self.width - self.height // 2 - self.time_width) < self.text_width

  def draw(self, canvas):
    text_color = graphics.Color(255, 255, 255)
    time_color = graphics.Color(0, 200, 17)

    graphics.DrawText(canvas, self.text_font, self.text_x_pos, self.y_pos-4, text_color, self.final_stop)
    x = self.width - self.time_width

    row_top = self.y_pos - 16
    for y in range(row_top, self.y_pos):
      graphics.DrawLine(canvas, 0, y, self.height // 2 - 1, y, BLACK)
      graphics.DrawLine(canvas, x, y, self.width - 1, y, BLACK)

    graphics.DrawText(canvas, self.text_font, x, self.y_pos-4, time_color, self.first_time_mins)

    canvas.SetImage(self.logo, 1, self.y_pos - 16 + 1)

    # canvas = self.matrix.SwapOnVSync(canvas)
    now = time.monotonic()
    if self.first_disp:
      if now - self.first_disp_time > 2:
        self.first_disp = False
        self.scroll_started_at = now
    elif self.scroll:
      elapsed = now - self.scroll_started_at
      self.text_x_pos = self.text_start_x - int(elapsed * self.scroll_speed)
      if self.text_x_pos + self.text_width < 0:
        self.text_x_pos = self.text_start_x
        self.first_disp = True
        self.first_disp_time = now
        self.scroll_started_at = None

  @property
  def text_offset(self):
    return 1

  @staticmethod
  def format_time(entry):
    return f"{entry}min"
  

class MTAManager:
  def __init__(self):
    options = RGBMatrixOptions()
    options.rows = 32
    options.cols = 128
    options.gpio_slowdown = 4
    options.chain_length = 1
    options.parallel = 1
    options.hardware_mapping = "adafruit-hat"

    self.matrix = RGBMatrix(options=options)

    self.transit = TransitClient("http://127.0.0.1:5000")
    self.text_font = graphics.Font()
    self.text_font.LoadFont("../rpi-rgb-led-matrix-master/fonts/helvR12.bdf")

  @property
  def width(self):
    """Get the display width."""
    if hasattr(self, 'matrix') and self.matrix is not None:
      return self.matrix.width
    else:
      return 128

  @property
  def height(self):
    """Get the display height."""
    if hasattr(self, 'matrix') and self.matrix is not None:
      return self.matrix.height
    else:
      return 32

  def draw_subway_combined(self, data, canvas, duration=15):
    if len(data) == 0:
      return
    end_time = time.monotonic() + duration

    row_1 = Row(canvas, self.text_font, True, self.width, self.height, data[0])
    row_2 = (
      Row(canvas, self.text_font, False, self.width, self.height, data[1])
      if len(data) > 1
      else None
    )

    while time.monotonic() < end_time:
      frame_started_at = time.monotonic()
      canvas.Fill(0, 0, 0)

      row_1.draw(canvas)
      if row_2 is not None:
        row_2.draw(canvas)

      canvas = self.matrix.SwapOnVSync(canvas)

      time.sleep(max(0.05 - (time.monotonic() - frame_started_at), 0))

  def run(self, station_id, displays, cutoffs):
    canvas = self.matrix.CreateFrameCanvas()

    while True:
      for display, cutoff in zip(displays, cutoffs):
        data = self.transit.get_transit(station_id, display)
        cutoff_data = [entry for entry in data if entry[2] > cutoff]
        self.draw_subway_combined(cutoff_data, canvas=canvas, duration=15)


  
    
