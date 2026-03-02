# Time complexity = a
# Space complexity = 3
def multiply(a):
    mul = 1
    for i in range(1, a + 1):
        mul = mul * i
    return mul
a = int(input("Enter a number: "))
result = multiply(a)

print(f"The multiplication is {result}")