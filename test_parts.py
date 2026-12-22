from parts.position import position

# A made-up answer, so the tests don't need the internet
ISS = {
    "latitude": 16.8123,
    "longitude": 79.1049,
    "altitude": 420.3,
    "velocity": 27576.2,
    "visibility": "daylight",
    "timestamp": 1797972102,
}


def test_position_is_rounded():
    assert "Latitude: 16.81" in position(ISS)
    assert "Longitude: 79.1" in position(ISS)
