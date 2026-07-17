


a = []  #chceme soubor nacist do a[][]
#/local/data/even.py
#D:\Python\Programy\matrix.txt
import sys
inputFile = sys.argv[1]
f = open(inputFile, 'r')
for line in f: #brát postupně čísla z matice po řádcích
    nums = list(map(int, line.split())) #převod na čísla 1,2,3,5,5
    a.append(nums) # zápis do 2 pole
b = a 
even_count = 0 # o kterého čísla se to má počítat
we = [] # založení nového pole
m = [] # opět zaožení nového pole
for k in range(len(b)): # počet všech řádků
    for i in b[k]: # vypsat postupně všechny řádky
        """
        print(i)
        """
        
        if (i % 2) == 0: # +1 se přičte pokud je modulo každého čísla řádku, (postupně pro každý řádek)
            even_count += 1
            
            
    m.append(even_count) # dá do pole kolik je čísel dělených 2 
    even_count = 0 # začne se počítat zase od nuly
    """
        
    print(even_count)
    print("_______________")
    """
n = m
"""
print(n)
"""
o = max(n) # vyhodnotí se max řádku ve kterém je nevíce čísel děl. 2
for l in range(len(n)): # vypočáta se počet řádků
    if o == n[l]: # pokud je maximální počet čísel děl. 2 roven číslo v poli n, tak se vypíše daný řádek
        print(l)



#________________
for k in range(len(b[0])): # určí se délka počtu prvků v řádku 
    for i in range(len(b)): # určí se počet řádků
        if (b[i][k]%2)==0: # teď se pojede postupně po sloupcích a vyhodnotí se všechny čísla, která jsou děl. 2 - pak se přičte +1
            even_count += 1
            
            
    we.append(even_count) # dá se počet prvků děl. 2 do pole
    even_count = 0 # začne se zase počtat od 0
q = we 
#print(m)


o = max(q) # vyhodnotí se maximální číslo z pole o
for l in range(len(q)): # určí se počet délky pole q = počet sloupců
    if o == q[l]: # vypíše číslo každého sloupce z pole, kde je max. prvků děl. 2 
        print(l)
