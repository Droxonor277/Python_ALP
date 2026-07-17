
"""
C:\Programs\polyvalue\polyvalue1.txt
Vstup:
1 0 0.5

Výstup:
1 2 0
"""

"""
C:\Programs\polyvalue\polyvalue2.txt
Vstup:
0.5 1 -1

Výstup:
0 3 1
"""

"""
C:\Programs\polyvalue\polyvalue3.txt
Vstup:
-0.5 0.2 0.4 -0.7 1.0 1.5 3.4 -2.5

Výstup:
7 4 5
"""

#e = "e" + "e" + "e"
#print(e)  


a = []
d = []
"""
f = open("C:\Programs\polyvalue\polyvalue3.txt","r")
for line in f:
    nums = list(map(float,line.split()))
    a.append(nums)
"""
p = ["0","1","2","3","4","5","6","7","8","9"]
f = input().split()
#print(f)
    #nums = list(map(float,line.split()))
    #if nums == []:
    #    pass
    #else:
    #    a.append(nums)
r = []
for i in f:
    r.append(float(i))

#print(r)
b = []
for i in r:
    #print(i)
    #type(i)
    fx = (1/2)*pow(i,4)-pow(i,3)-2*pow(i,2)+i
    b.append(fx)

#print(b)

for i in range(len(b)):
    if max(b) == b[i]:
        print(i, end = " ")
        

h = 0
for k in range(len(b)):
    if b[k] < 0:
        h += 1

print(h, end= " ")
#print(a[0][1])


c = []
for j in range(len(r)):
    fxxx = b[j]*((r[j])**2)
    c.append(fxxx)

#print(c)
for i in range(len(c)):
    #print(i)
    if min(c) == c[i]:
        print(i)
        break

