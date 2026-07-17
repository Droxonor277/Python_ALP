








def GCD2(a,b):
   # itera = 0
    while b!=0: # cely proces se opakuje dokud b se nerovná nule
       # itera+=1
        t=b # cislo bse uloží do b
        b=a%b # cislo b se prepise modulem cisla a a b
        a = t # cislo a se prepise cislem t neboli cislem b
    return a

k = int(input())
if k < 2:
    print('ERROR')
    quit()


else:
    if 1 < k <= 10:

        for n in range(1,k+1):
            for m in range(1,k+1):
                if 1<GCD2(m,n): # true = všechny společní dělitele m a n větši nez jedna
                    print("x",end="") #napsat pismeno x a pokracovat na stejném řádku
                    if m==k and m!=n: # konec řádku
                        print("") #přeskočit na další řádek
                        print((2*k-1)*"-") #vygenerovat - mezi jednotlivými řádky
                    
                    elif m!=n or n != k: 
                        print("|", end="") #čára mezi řádkama - zusttat na radku
                    #else:
                     #   print("|", end="") 


                else: 
                    print(" ",end="") #mezera a (end= "") - zusttat na radku 
                    if m==k and m != n: #konec radku
                        print("") #přeskočit na další řádek
                        print((2*k-1)*"-") #vygenerovat - mezi jednotlivými řádky
                        #2*k - pro kazdé cislo jedna carka, ale na konci/na zacatku nemuze být takže -1!
                    elif m!=n or n !=k: 
                        print("|", end="") #čára mezi řádkama - zusttat na radku 
                    #else:
                     #   print("|", end="")
            #if debug
            #print("zrovna pocitam s m:\t ", m)
    else:
        for n in range(k-9,k+1): # od k-9 do k+1, protoze program vzdy bere od něceho do něceho - 1 
            for m in range(k-9,k+1):
                if 1<GCD2(m,n): 
                    print("x",end="") #napsat pismeno x a pokracovat na stejném řádku
                    if m==k and m!= n: #jsem na konci radku
                        print(" ") #přeskočit na další řádek
                        print((10+9)*"-")  # bude tam 10 cisel a 9 mezer, tutíž tam bude muset být 19 (-), aby byly pod kazdým znakem
                    elif m!=n or n !=k:
                        print("|", end="") #čára mezi řádkama - zusttat na radku 


                else:
                    print(" ",end="") #mezera - zusttat na radku 
                    if m==k and m!=n: #jsem na konci radku
                        print(" ")
                        print(19*"-")
                    elif m!=n or n !=k:
                        print("|", end="") #čára mezi řádkama - zusttat na radku 