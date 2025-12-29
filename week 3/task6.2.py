import math

def triangle_area_by_sides(a, b, c):
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return area

a = float(input("Side a: "))
b = float(input("Side b: "))
c = float(input("Side c: "))
d = float(input("Side d: "))
e = float(input("Diagonal (between a-b and c-d): "))

area1 = triangle_area_by_sides(a, b, e)
area2 = triangle_area_by_sides(c, d, e)

print(f"Area of quadrilateral = {area1 + area2:.3f}")