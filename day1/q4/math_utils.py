
import math

def cube_volume(side):
    return side ** 3

def sphere_volume(radius):
    return (4/3) * math.pi * radius ** 3

def cylinder_volume(radius, height):
    return math.pi * radius ** 2 * height

def cuboid_volume(length, width, height):
    return length * width * height
