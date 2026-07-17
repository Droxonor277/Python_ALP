
import sys
import copy

a = []
#f = open("C:\Programs\Fronta1.txt","r")
#for line in f:
for line in sys.stdin:
    #print(line)
    nums = list(line.split())
    a.append(nums)
#print(a)

#print(a[5][1])
"""
for i in range(len(a)):
    a[i][0] = int(a[i][0])
print(a)
"""
b = []
for i in range(len(a)):
    a[i][0] = int(a[i][0])
    b.append(int(a[i][0]))
#print(a)
#print(b)

g = 0
l = 0
f = []
d = []
for k in b:
    g += 1
    #print(k)
    if k == -1:
        #print(b[:g])
        for j in b[:g]:
            if j not in f:
                if l < j:
                    l = j
        f.append(l)
        l = 0

#print(f)

c =[]
i = 0
while len(b) > 0:
    c.insert(i,max(b))
    i += 1
    b.remove(max(b))

#print(c)
for i in c:   
    if i not in f:
        f.append(i)

#print(f)            
f.remove(-1)
#print(f)

l = 1
e = []
for i in f:
    for k in range(len(a)):
        if i == a[k][0]:
            e.insert(l,a[k])
            l += 1
            #if i == -1:
            #    break
#print(e)


for i in range(len(e)):
    print(e[i][1])


"""
w = [1,2,3]
s = [1,5,3]
s.extend(w)
print(s)
result = [1, 5, 3, 1, 2, 3]

s = [1,5,3]
print(s + w)
result = [1, 5, 3, 1, 2, 3]
"""

"""
l = 1
d = []
for i in c:
    #print(i)
    if i == -1:
        d.insert(0,[-1])
        break

    for k in range(len(a)):
        if i == a[k][0]:
            d.insert(l,a[k])
            l += 1
            #if i == -1:
            #    break
print(d)

if d[0][0] == -1:
    for i in range(len(d)-1):
        print(d[i+1][1])
"""