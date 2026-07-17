

"""
příklady vztupů:
5
1.5

výstup:
8.725
"""

"""
příklady vztupů:
20
-1.5

výsput:
198247.23015436507
"""


n = int(input())
x = float(input())
#print(n,x)
F = {}
def rekurze(n,x):
    """
    if n == 0:
        print(1)
        quit()
    elif n == 1:
        print(x)
        quit()
    elif n == 2:
        print(x*x)
        quit()
    """
    
    if n in F: 
        return F[n] 
    if n == 0:
        F[n] = 1 
        return 1
    if n == 1:
        F[n] = x
        return x
    if n == 2:
        F[n] = x**2
        return x**2 

    
    value = float(2/n)*rekurze(n-1,x) + float((-1)**n)*float((n+1)/n)*rekurze(n-2,x) +float(n/x)*rekurze(n-3,x)
    #print(value)
    F[n] = value
    return value



#rekurze(n,x)
print(round(rekurze(n,x),9))