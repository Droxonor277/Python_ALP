a=int(input())
b=int(input())



if b <= a:
    sum = 0
    for i in range(b, a+1):
        sum +=i**3



else:
    sum = 0
    for i in range(a, b+1):
        sum += i**3
    

print(sum)

