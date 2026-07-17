
x = float(input())

# x je vztup programu a zároveň konstanta
# f(x)=10**y-x
if x > 0:
    if x > 1:
        zmenseni = len(str(int(x))) + 1
        L = 0
        R = zmenseni
        M = (L + R) / 2

        while abs(L-R) > 1e-10:
            M = (L + R) / 2

            vL = (10**L) - x
            vM = (10**M) - x
            vR = (10**R) - x 

            if vM == 0:
                break

            elif (vL > 0 and vM > 0) or (vL < 0 and vM < 0):
                L = M
            else: 
                (vR > 0 and vM > 0) or (vR < 0 and vM < 0)
                R = M
        print( M )
    elif (x < 1):
        L = -(1 / x)
        R = 0
        M = (L + R) / 2

        while abs (L - R) > 1e-10:
            M = (L + R) / 2
            vL = (10**L) - x
            vM = (10**M) - x
            vR = (10**R) - x
            if vM == 0:
                break
            elif (vL < 0 and vM < 0) or (vL > 0 and vM > 0):
                L = M
            else: 
                (vR > 0 and vM > 0) or (vR < 0 and vM < 0)
                R = M
        print( M )
else:
    print("Špatné hodnota")
