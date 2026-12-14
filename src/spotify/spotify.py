from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import time
from matrix_setup import create_matrix, graphics
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from display_app import DisplayApp
import os
from dotenv import load_dotenv

load_dotenv()

ASSETS_DIR = Path(__file__).resolve().parent / "assets"

class SpotifyApp(DisplayApp):
  def __init__(self):
    self.matrix = create_matrix()
    self.text_font = graphics.Font()
    self.text_font.LoadFont("../rpi-rgb-led-matrix-master/fonts/helvR12.bdf")
    self.spotify = spotipy.Spotify(auth_manager=SpotifyOAuth(
      client_id=os.getenv("SPOTIFY_CLIENT_ID"),
      client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
      scope="user-read-currently-playing user-read-playback-state",
      redirect_uri="http://127.0.0.1:8888/callback"
    ))

  def run(self, image_path=ASSETS_DIR / "rohan1.png"):
    canvas = self.matrix.CreateFrameCanvas()
    canvas.Fill(0, 0, 0)

    image = Image.open(image_path).convert("RGB")
    image.thumbnail((128, 32), Image.Resampling.LANCZOS)
    x = (128 - image.width) // 2
    y = (32 - image.height) // 2
    canvas.SetImage(image, x, y)

    while True:
      canvas = self.matrix.SwapOnVSync(canvas)

manager = SpotifyApp()
print(manager.spotify.current_user_playing_track())




  
