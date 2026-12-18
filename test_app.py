from app import target

def test_range():
    points = [(0, 0)] * 21
    assert target(points) is None
    points[9] = (0, 100)
    for distance, expected in [(0, 0), (77.5, .5), (160, 1)]:
        points[8] = (distance, 0)
        assert abs(target(points) - expected) < .001

if __name__ == "__main__":
    test_range()
