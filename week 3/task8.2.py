def swap_first_last(arr):
    if len(arr) < 2:
        return arr.copy()
    new_arr = arr.copy()
    new_arr[0], new_arr[-1] = new_arr[-1], new_arr[0]
    return new_arr

m = int(input("Enter length m: "))
A = []
for i in range(m):
    A.append(int(input(f"A[{i}] = ")))

print("Original array:", A)
B = swap_first_last(A)
print("After swap:", B)