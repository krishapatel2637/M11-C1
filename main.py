# Time complexity = a
# Space complexity = 3
a = int(input("Enter a number:"))
mul = 1
for i in range(1,a+1):
    mul = mul * i
print(f"The multiplication is {mul}")