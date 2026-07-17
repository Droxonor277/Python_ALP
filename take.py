




hracA = input()
hracA = hracA.split()

for i in range(len(hracA)):
    hracA[i] = int(hracA[i])
    if hracA[i]<0:
        print('ERROR')
        quit()

# [1, 1, 1, 1] len([1, 1, 1, 1]) > 4

hracB = input().split()

for i in range(len(hracB)): 
    hracB[i] = int(hracB[i])
    if hracB[i]<0:
        print('ERROR')
        quit()

# for cislo in hracB:
#     if cislo<0:
#         print('ERROR')
#         quit()

if len(hracA) != len(hracB):
    print('ERROR')
    quit()

karty_na_sotole = 0
pocet_karet_A = 0
pocet_karet_B = 0
for i in range(len(hracB)):
    if hracA[i] == hracB[i]:
        karty_na_sotole += 2
    if hracA[i] < hracB[i]:
        pocet_karet_B = pocet_karet_B + karty_na_sotole + 2
        karty_na_sotole = 0
    if hracA[i] > hracB[i]:
        pocet_karet_A = pocet_karet_A + karty_na_sotole + 2
        karty_na_sotole = 0

rozdil = pocet_karet_A - pocet_karet_B
print(rozdil)
quit()
