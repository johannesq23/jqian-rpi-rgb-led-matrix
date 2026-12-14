import time
import queue
import threading
from mta.transit_client import TransitClient
from mta.constants import FINAL_STOPS, LINE_LOGOS
from display_app import DisplayApp

from matrix_setup import graphics

BLACK = graphics.Color(0, 0, 0)

def worker(transit_client, station_id, displays, stop_event, result_queue,
           refresh_seconds):
  """Fetch transit data in the background and publish results for update()."""
  if not displays:
    return
  while not stop_event.is_set():
    for index, display in enumerate(displays):
      if stop_event.is_set():
        break
      try:
        result_queue.put((index, transit_client.get_transit(station_id, display), None))
      except Exception as error:
        result_queue.put((index, None, error))
      if stop_event.wait(refresh_seconds):
        break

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
    self.data = []
    self.rows = None
    self.result_queue = queue.Queue()
    self.stop_event = None
    self.background_api_worker = None

  def on_enter(self, context):
    self.on_exit(context)
    while True:
      try:
        self.result_queue.get_nowait()
      except queue.Empty:
        break
    self.stop_event = threading.Event()
    self.background_api_worker = threading.Thread(
      target=worker,
      args=(self.transit, self.station_id, self.displays, self.stop_event,
            self.result_queue, self.refresh_seconds),
      daemon=True,
    )
    self.background_api_worker.start()

  def update(self, context, dt):
    while True:
      try:
        index, data, error = self.result_queue.get_nowait()
      except queue.Empty:
        break
      if error is not None:
        print(f"Transit fetch failed for display {index}: {error}")
        continue
      cutoff = self.cutoffs[index]
      self.data = [entry for entry in data if entry[2] > cutoff][:2]
      self.rows = None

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
    if self.stop_event is not None:
      self.stop_event.set()
    if self.background_api_worker is not None:
      self.background_api_worker.join(timeout=8)
    self.background_api_worker = None
    self.stop_event = None
