import json
import urllib.request

ISS_URL = "https://api.wheretheiss.at/v1/satellites/25544"


# Downloads where the space station is right now. It looks like this:
# {"latitude": 16.8, "longitude": 79.1, "altitude": 420.3, "velocity": 27576.2,
#  "visibility": "daylight", "timestamp": 1797972102, ...}
def get_iss():
    with urllib.request.urlopen(ISS_URL) as response:
        return json.load(response)


# Asks which country is below a point. "??" means the ocean:
# {"country_code": "IN", ...}
def get_place(latitude, longitude):
    url = f"https://api.wheretheiss.at/v1/coordinates/{latitude},{longitude}"
    with urllib.request.urlopen(url) as response:
        return json.load(response)
