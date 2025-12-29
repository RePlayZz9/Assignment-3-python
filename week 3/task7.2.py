n = int(input("Enter a non-negative integer: "))
if n < 0:
    print("Error: number must be non-negative.")
else:
    octal = oct(n)[2:] 
    padded = octal.zfill(10)
    print(padded)