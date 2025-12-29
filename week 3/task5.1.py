def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def reduce_fraction(num, den):
    g = gcd(abs(num), abs(den))
    return num // g, den // g

A = int(input("A: "))
B = int(input("B: "))
C = int(input("C: "))
D = int(input("D: "))

num = A * D - C * B
den = B * D

if den == 0:
    print("Error: zero denominator.")
else:
    num_r, den_r = reduce_fraction(num, den)
    if den_r < 0:
        num_r, den_r = -num_r, -den_r
    print(f"Result: {num_r}/{den_r}")