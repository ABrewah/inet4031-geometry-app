import math
import sphere

def test_small_radius():
    assert round(sphere.volume(1), 5) == round((4/3)*math.pi*(1**3), 5)

def test_medium_radius():
    assert round(sphere.volume(3), 5) == round((4/3)*math.pi*(27), 5)

def test_large_radius():
    assert round(sphere.volume(10), 5) == round((4/3)*math.pi*(1000), 5)