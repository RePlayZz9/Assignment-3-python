import math
def area_circle(r):
    return math.pi * r ** 2

def area_triangle(a, b, c=None):
    if c is None:
        return 0.5 * a * b
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))

def area_rectangle(a, b):
    return a * b

def area_square(a):
    return a * a

def area_parallelogram(base, height):
    return base * height

def area_trapezoid(a, b, h):
    return 0.5 * (a + b) * h

if __name__ == "__main__":
    print("Circle (r=3):", area_circle(3))
    print("Triangle (3,4,5):", area_triangle(3, 4, 5))
    print("Right triangle (3,4):", area_triangle(3, 4))
    print("Rectangle (2,5):", area_rectangle(2, 5))
    print("Square (4):", area_square(4))
    print("Parallelogram (6,3):", area_parallelogram(6, 3))
    print("Trapezoid (3,5,4):", area_trapezoid(3, 5, 4))