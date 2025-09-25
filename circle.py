import math

def circle_area(radius):
    return math.pi * radius **2

def triangle_area(base, height):
    return 0.5 * base * height

def square_area(length):
    return length * length

def rectangle_area(length, width):
    return length * width

def circumference_area(radius):
    return 2 * math.pi *radius

def main():
    area1 = circle_area(5)
    area2 = triangle_area(5, 5)
    area3 = square_area(5)
    area4 = rectangle_area(5, 5)
    circum = circumference_area (5)
    print ("Area of circle", area1)
    print ("Area of triangle", area2)
    print ("Area of square", area3)
    print ("Area of rectangle", area4)
    print ("Circumference:", circum)
main()