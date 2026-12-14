import time
from mta.transit_client import TransitClient
from mta.constants import FINAL_STOPS, LINE_LOGOS
from display_app import DisplayApp
import threading

from matrix_setup import graphics

BLACK = graphics.Color(0, 0, 0)

def worker(transit_client, station_id, displays):
  data = [None] * len(displays)
  for i, display in enumerate(displays):
    data[i] = transit_client.get_transit(station_id, display)
  time.sleep(5)
  pass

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
  

class TransitApp(DisplayApp):
  def __init__(self, station_id, displays, cutoffs, transit=None, refresh_seconds=15):
    self.station_id = station_id
    self.displays = displays
    self.cutoffs = cutoffs
    self.transit = transit or TransitClient("http://127.0.0.1:5000")
    self.refresh_seconds = refresh_seconds
    self.text_font = graphics.Font()
    self.text_font.LoadFont("../rpi-rgb-led-matrix-master/fonts/helvR12.bdf")
    self.display_index = 0
    self.next_update = 0
    self.data = []
    self.rows = None
    self.background_api_worker = threading.Thread(target=worker, args=(self.transit, station_id, displays))

  def on_enter(self, context):
    self.next_update = 0
    self.background_api_worker.start()

  def update(self, context, dt):
    if not self.displays:
      self.data = []
      return
    now = time.monotonic()
    if now < self.next_update:
      return
    display = self.displays[self.display_index]
    cutoff = self.cutoffs[self.display_index]
    data = self.transit.get_transit(self.station_id, display)
    self.data = [entry for entry in data if entry[2] > cutoff][:2]
    self.rows = None
    self.display_index = (self.display_index + 1) % len(self.displays)
    self.next_update = now + self.refresh_seconds

  def render(self, context, canvas):
    canvas.Fill(0, 0, 0)
    if self.rows is None:
      self.rows = [
        Row(canvas, self.text_font, index == 0, context.matrix.width,
            context.matrix.height, entry)
        for index, entry in enumerate(self.data)
      ]
    for row in self.rows:
      row.draw(canvas)

  def on_exit(self, context):
    pass
