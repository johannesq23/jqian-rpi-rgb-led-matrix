from enum import Enum
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

class Direction(Enum):
    NORTH = "N"
    SOUTH = "S"

ASSETS_DIR = Path(__file__).resolve().parent / "assets"

LINE_LOGOS = {
    "1": Image.open(ASSETS_DIR / "1.png").convert("RGB"),
    "2": Image.open(ASSETS_DIR / "2.png").convert("RGB"),
    "3": Image.open(ASSETS_DIR / "3.png").convert("RGB"),
    "4": Image.open(ASSETS_DIR / "4.png").convert("RGB"),
    "5": Image.open(ASSETS_DIR / "5.png").convert("RGB"),
    "6": Image.open(ASSETS_DIR / "6.png").convert("RGB"),
    "7": Image.open(ASSETS_DIR / "7.png").convert("RGB"),
    "a": Image.open(ASSETS_DIR / "a.png").convert("RGB"),
    "b": Image.open(ASSETS_DIR / "b.png").convert("RGB"),
    "c": Image.open(ASSETS_DIR / "c.png").convert("RGB"),
    "d": Image.open(ASSETS_DIR / "d.png").convert("RGB"),
    "e": Image.open(ASSETS_DIR / "e.png").convert("RGB"),
    "f": Image.open(ASSETS_DIR / "f.png").convert("RGB"),
    "g": Image.open(ASSETS_DIR / "g.png").convert("RGB"),
    "j": Image.open(ASSETS_DIR / "j.png").convert("RGB"),
    "l": Image.open(ASSETS_DIR / "l.png").convert("RGB"),
    "n": Image.open(ASSETS_DIR / "n.png").convert("RGB"),
    "q": Image.open(ASSETS_DIR / "q.png").convert("RGB"),
    "r": Image.open(ASSETS_DIR / "r.png").convert("RGB"),
    "w": Image.open(ASSETS_DIR / "w.png").convert("RGB"),
    "z": Image.open(ASSETS_DIR / "z.png").convert("RGB"),
}

FINAL_STOPS = {
    "1": {
        Direction.NORTH: "Van Cortlandt Park-242 St",
        Direction.SOUTH: "South Ferry",
    },
    "2": {
        Direction.NORTH: "Wakefield-241 St",
        Direction.SOUTH: "Flatbush Ave-Brooklyn College",
    },
    "3": {Direction.NORTH: "Harlem-148 St", Direction.SOUTH: "New Lots Ave"},
    "4": {Direction.NORTH: "Woodlawn", Direction.SOUTH: "Crown Heights-Utica Ave"},
    "5": {
        Direction.NORTH: "Eastchester-Dyre Ave",
        Direction.SOUTH: "Flatbush Ave-Brooklyn College",
    },
    "6": {
        Direction.NORTH: "Pelham Bay Park",
        Direction.SOUTH: "Brooklyn Bridge-City Hall",
    },
    "7": {
        Direction.NORTH: "Flushing-Main St",
        Direction.SOUTH: "34 St-Hudson Yards",
    },
    "a": {Direction.NORTH: "Inwood-207 St", Direction.SOUTH: "Far Rockaway-Mott Ave"},
    "b": {Direction.NORTH: "Bedford Park Blvd", Direction.SOUTH: "Brighton Beach"},
    "c": {Direction.NORTH: "168 St", Direction.SOUTH: "Euclid Ave"},
    "d": {
        Direction.NORTH: "Norwood-205 St",
        Direction.SOUTH: "Coney Island-Stillwell Av",
    },
    "e": {
        Direction.NORTH: "Jamaica Center-Parsons/Archer",
        Direction.SOUTH: "World Trade Center",
    },
    "f": {
        Direction.NORTH: "Jamaica-179 St",
        Direction.SOUTH: "Coney Island-Stillwell Av",
    },
    "g": {Direction.NORTH: "Court Sq", Direction.SOUTH: "Church Av"},
    "j": {
        Direction.NORTH: "Jamaica Center-Parsons/Archer",
        Direction.SOUTH: "Broad St",
    },
    "l": {
        Direction.NORTH: "8 Av",
        Direction.SOUTH: "Canarsie-Rockaway Pkwy",
    },
    "n": {
        Direction.NORTH: "Astoria-Ditmars Blvd",
        Direction.SOUTH: "Coney Island-Stillwell Av",
    },
    "q": {Direction.NORTH: "96 St", Direction.SOUTH: "Coney Island-Stillwell Av"},
    "r": {
        Direction.NORTH: "Forest Hills-71 Av",
        Direction.SOUTH: "Bay Ridge-95 St",
    },
    "w": {
        Direction.NORTH: "Astoria-Ditmars Blvd",
        Direction.SOUTH: "Whitehall St-South Ferry",
    },
    "z": {
        Direction.NORTH: "Jamaica Center-Parsons/Archer",
        Direction.SOUTH: "Broad St",
    },
}
