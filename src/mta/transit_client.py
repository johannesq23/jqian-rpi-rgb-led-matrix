import requests
from collections import defaultdict
from datetime import datetime, timezone
from mta.constants import Direction

class TransitClient:
  def __init__(self, base_url):
    self.base_url = base_url.rstrip("/")

  def fetch_data(self, station_id):
    """Fetch raw API data."""
    url = f"{self.base_url}/by-id/{station_id}"
    response = requests.get(url, timeout=7)
    response.raise_for_status()
    return response.json()

  def get_transit(self, station_id, lines):
    """
    ("id", [("station1", Direction), ("station2", Direction)])
    """

    data = self.fetch_data(station_id).get("data", [])[0]
    cleaned_data = defaultdict(lambda: defaultdict(list))

    for direction in Direction:
      for stop in data[direction.value]:
        cleaned_data[stop["route"]][direction].append(datetime.fromisoformat(stop["time"]))

    output = []
    for line_id, direction in lines:
      for dt in cleaned_data[line_id][direction]:
        delta = dt - datetime.now(dt.tzinfo)
        zeroed = max(0, int(delta.total_seconds() / 60))
        output.append(((str.lower(line_id), direction, zeroed)))
    return sorted(output, key=lambda out: out[2])

transit = TransitClient("http://127.0.0.1:5000")

if __name__ == "__main__":
  print(transit.get_transit(("229", [("4", Direction.NORTH), ("5", Direction.NORTH)])))
