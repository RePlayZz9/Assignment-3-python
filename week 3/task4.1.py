def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def reduce_fraction(num, den):
    g = gcd(abs(num), abs(den))
    return num // g, den // g

A = int(input("A (numerator of 1st fraction): "))
B = int(input("B (denominator of 1st fraction): "))
C = int(input("C (numerator of 2nd fraction): "))
D = int(input("D (denominator of 2nd fraction): "))

num = A * D
den = B * C

if den == 0:
    print("Error: division by zero (C or B is zero).")
else:
    num_r, den_r = reduce_fraction(num, den)
    if den_r < 0:
        num_r, den_r = -num_r, -den_r
    print(f"Result: {num_r}/{den_r}")