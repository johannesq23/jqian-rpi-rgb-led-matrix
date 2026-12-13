from mta.constants import Direction
from mta.transit import MTAManager

subways_to_display = [
  [("4", Direction.NORTH), ("5", Direction.NORTH)],
  [("2", Direction.NORTH), ("3", Direction.NORTH)],
  [("A", Direction.NORTH), ("C", Direction.NORTH)],
  [("J", Direction.NORTH),],
]
cutoffs = [7, 5, 5, 7]

manager = MTAManager()
manager.run("229", subways_to_display, cutoffs)
