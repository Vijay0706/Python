n = int(input("Enter the number: "))
i = 1
res = 0
while i <= n//2:
    if n%i == 0:
        res += i
if n == res:
    print("perfect number")
else:
    print("Not a perfect number")
            
