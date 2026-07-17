

import sys
inputFile = sys.argv[1]
#'D:\Python\Programy\matrix4.txt'
a = []
f = open(inputFile, 'r')
for line in f: #brát postupně čísla z matice po řádcích
    nums = list(line.split()) #převod na čísla 1,2,3,5,5
    a.append(nums) #zápis do 2 pole
#print(a)
k = len(a)
l = len(a[0])
#print(k,l)





def number1x(m,r,s):
    count = 0
    if 1<r and r<k-2:
        for rr in range(r-2,r+2+1): 
            for cc in range(s,s+1):

                if m[rr][cc] == "x":
                    count += 1
    else:
        pass
    return count
def number1o(m,r,s):
    count = 0
    if 1<r and r<k-2:
        for rr in range(r-2,r+2+1): 
            for cc in range(s,s+1):

                if m[rr][cc] == "o":
                    count += 1
    else:
        pass
    return count
"""
o 
o 
o 
o 
o
"""
#number1x(a,2,4)
#-------------------
def number2x(m,r,s):
    count = 0
    if 1<s and s<l-2:
        for rrr in range(r,r+1):
            for ccc in range(s-2,s+2+1):

                if m[rrr][ccc] == "x":
                    count += 1
    else:
        pass

    return count
def number2o(m,r,s):
    count = 0
    if 1<s and s<l-2:
        for rrr in range(r,r+1):
            for ccc in range(s-2,s+2+1):

                if m[rrr][ccc] == "o":
                    count += 1
    else:
        pass

    return count   
"""
x x x x x
"""
#number2x(a,2,4)
#-------------------
def number3x(m,r,s):
    count = 0
    a = 0
    if (1<r and r<k-2) and (1<s and s<l-2):
        for rrrr in range(r-2,r-1):
            for cccc in range(s-2,s-1):        
                if m[rrrr][cccc] == "x":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r-1,r):
            for cccc in range(s-1,s):        
                if m[rrrr][cccc] == "x":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r,r+1):
            for cccc in range(s,s+1):        
                if m[rrrr][cccc] == "x":
                    count += 1
        a += count
        count = 0            
        for rrrr in range(r+1,r+2):
            for cccc in range(s+1,s+2):        
                if m[rrrr][cccc] == "x":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r+2,r+3):
            for cccc in range(s+2,s+3):        
                if m[rrrr][cccc] == "x":
                    count += 1            
        a += count
    else:
        pass
    return a
"""
x
  x
    x
      x
        x
"""
def number3o(m,r,s):
    count = 0
    a = 0
    if (1<r and r<k-2) and (1<s and s<l-2):
        for rrrr in range(r-2,r-1):
            for cccc in range(s-2,s-1):        
                if m[rrrr][cccc] == "o":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r-1,r):
            for cccc in range(s-1,s):        
                if m[rrrr][cccc] == "o":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r,r+1):
            for cccc in range(s,s+1):        
                if m[rrrr][cccc] == "o":
                    count += 1
        a += count
        count = 0            
        for rrrr in range(r+1,r+2):
            for cccc in range(s+1,s+2):        
                if m[rrrr][cccc] == "o":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r+2,r+3):
            for cccc in range(s+2,s+3):        
                if m[rrrr][cccc] == "o":
                    count += 1            
        a += count
    else:
        pass
    return a
#number3x(a,3,5)
#--------------------
def number4x(m,r,s):
    count = 0
    a = 0
    if (1<r and r<k-2) and (1<s and s<l-2):
        for rrrr in range(r+2,r+2+1):
            for cccc in range(s-2,s-1):        
                if m[rrrr][cccc] == "x":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r+1,r+2):
            for cccc in range(s-1,s):        
                if m[rrrr][cccc] == "x":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r,r+1):
            for cccc in range(s,s+1):        
                if m[rrrr][cccc] == "x":
                    count += 1
        a += count
        count = 0            
        for rrrr in range(r-1,r):
            for cccc in range(s+1,s+2):        
                if m[rrrr][cccc] == "x":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r-2,r-1):
            for cccc in range(s+2,s+3):        
                if m[rrrr][cccc] == "x":
                    count += 1            
        a += count
    else:
        pass
    return a
number4x(a,3,3)

def number4o(m,r,s):
    count = 0
    a = 0
    if (1<r and r<k-2) and (1<s and s<l-2):
        for rrrr in range(r+2,r+2+1):
            for cccc in range(s-2,s-1):        
                if m[rrrr][cccc] == "o":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r+1,r+2):
            for cccc in range(s-1,s):        
                if m[rrrr][cccc] == "o":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r,r+1):
            for cccc in range(s,s+1):        
                if m[rrrr][cccc] == "o":
                    count += 1
        a += count
        count = 0            
        for rrrr in range(r-1,r):
            for cccc in range(s+1,s+2):        
                if m[rrrr][cccc] == "o":
                    count += 1
        a += count
        count = 0
        for rrrr in range(r-2,r-1):
            for cccc in range(s+2,s+3):        
                if m[rrrr][cccc] == "o":
                    count += 1            
        a += count
    else:
        pass
    return a
"""   
        x
      x
    x
  x 
x
"""
import copy
m= copy.deepcopy(a)
"""
g = (number1o(m,r,s) >= 5 or number2o(m,r,s) >= 5 or number3o(m,r,s) >= 5 or number4o(m,r,s) >=5)
f = (number1x(m,r,s) >= 5 or number2x(m,r,s) >= 5 or number3x(m,r,s) >= 5 or number4x(m,r,s) >=5)
"""
y=0
x=0
#z=0
foundSolution = True
for r in range(len(a)): # výpis počtu řádků
    for s in range(len(a[r])): # výpis počtu sloupců
       
        if number1o(m,r,s) >= 5 or number2o(m,r,s) >= 5 or number3o(m,r,s) >= 5 or number4o(m,r,s) >=5:
            #print("o")
            y += 1
            
            
        elif number1x(m,r,s) >= 5 or number2x(m,r,s) >= 5 or number3x(m,r,s) >= 5 or number4x(m,r,s) >=5:
            #print("x")
            x += 1
if x == 0 and y == 0:
    print(0)
elif x > 0 and y > 0:
    print("ERROR")
elif x > 0 and y == 0:
    print("x")
elif x == 0 and y > 0:
    print("o") 