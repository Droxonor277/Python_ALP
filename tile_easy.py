"""
Stones.txt
2 0 
1 2 1 1 0 2 
0 0 1 0 0 1 -1 2 
2 1
"""
"""
Řešení
0 0 3
0 1 3
0 2 1
1 0 3
1 1 2
1 2 4
2 0 2
2 1 2
-1 2 3
"""


import base
import sys
import copy
from PIL import Image
from PIL import ImageDraw

#"C:\Programs\Stones.txt"
size = int(sys.argv[1])
board = base.Board(size)
stones = base.loadStones(sys.argv[2])
#print(stones)

#return True pokud kameny leží všemi buňkami na desce 
def inBoard(p,q):
   """ return True if (p,q) is valid coordinate """
   return (q>= 0) and (q < size) and (p >= -(q//2)) and (p < (size - q//2))

#print(board.board)


#def Coordinate(stones,p,q):
"""
StonesColor = 0
for i in range(len(stones)):
   StonesColor += 1
   pp,qq = stones[i][0]
   print(pp,qq,StonesColor)
"""
"""
   if pp == 0 and qq == 0:
      pass
   else:
"""




def isStonessFree(stone, p,q, StoneColor):
   #return true jestliže stone může být položen na pozici (p,q)
   #přidej souřadnice (p,q) na všechny buňky stone
   for i in range(len(stone[StoneColor])):
      #print(i)
      pp,qq = stone[StoneColor][i]
      #print(pp,qq)
      pp += p
      qq += q
      if inBoard(pp,qq) and board.board[pp][qq] == 0:
         pass
      else:
         return False
   return True


def clearBoard(): 
   for p in board.board:   #get all 'p'
      for q in board.board[p]:  #all 'q' of 'p'
         board.board[p][q] = 0


def writeStoness(stone,p,q, StoneColor):
   #napiš Stone na pozici (p,q)
   #přidej souřadnice (p,q) na všechny buňky stone
   for i in range(len(stone[StoneColor])):
      pp,qq = stone[StoneColor][i]
      pp += p
      qq += q
      if board.board[pp][qq] == 0:
         board.board[pp][qq] = StoneColor+1
      else:
         pass
"""
def givestone():
"""
def givecoordinates(stone,p,q, StoneColor):
   for i in range(len(stone[StoneColor])):
      pp,qq = stone[StoneColor][i]
      pp += p
      qq += q
      return [pp,qq]


def GiveStone(centr_stones,StoneColor):
      return centr_stones[StoneColor-1]


def Presun(stones,stone1):
      ee,uu = stone1
      #print(ee,uu)
      pp,qq = stones
      #print(pp,qq)
      pp -= ee
      qq -= uu
      return [pp,qq]

def c_stones(stones):
   a=[]
   b=[]
   stonecolor = -1
   for i in range(len(stones)):
      stonecolor += 1
      #print(stonecolor)
      #print(stones[i][0]) 
      for k in range(len(stones[i])):
         #print(stones[i][2])
         #print(Presun(stones[stonecolor][k],stones[stonecolor][0]))
         x = Presun(stones[stonecolor][k],stones[stonecolor][0])
         a.append(x)
      b.append(a)
      a = []
   return b

centr_stones = copy.deepcopy(c_stones(stones))


def is_full(board):
   for p in board.board:    #vsechny sloupce v hraci deske
      for q in board.board[p]:   #vsechny radky, ktere nalezi sloupci p
         if board.board[p][q] == 0:
            return False
   return True


def isStoneFree(board,stone, p,q):
   #return true jestliže stone může být položen na pozici (p,q)
   #přidej souřadnice (p,q) na všechny buňky stone
   for i in range(len(stone)):
      #print(i)
      pp,qq = stone[i]
      #print(pp,qq)
      pp += p
      qq += q
      if inBoard(pp,qq) and board.board[pp][qq] == 0:
         pass
      else:
         return False
   return True

def writeStone(board,stone,p,q,stone_id):
   #napiš Stone na pozici (p,q)
   #přidej souřadnice (p,q) na všechny buňky stone
   for i in range(len(stone)):
      pp,qq = stone[i]
      pp += p
      qq += q
      board.board[pp][qq] = stone_id


def remove_stone(board, x, y, stone):
   for i in range(len(stone)):
      pp,qq = stone[i]
      pp += x
      qq += y
      board.board[pp][qq] = 0

 

def solve(board, dict_centr_stones,i, used):
    if is_full(board):
       return board
       #print("SOLUTION")
        
    #StoneColor = 0
    
    for stone_id in range(i, len(centr_stones)):
       #print(stone)
       stone = centr_stones[stone_id]
       #StoneColor += 1
       stone_id += 1
       if stone_id in used:
          continue

       for p in board.board:    #vsechny sloupce v hraci deske
          for q in board.board[p]:   #vsechny radky, ktere nalezi sloupci p
             if isStoneFree(board,stone, p,q):
                writeStone(board,stone,p,q,stone_id)
                if solve(board, centr_stones, i + 1  , used | {stone_id}):
                   return board
                remove_stone(board, p, q, stone)







#print(solve(board, centr_stones,0, set()))

def find_solution(board, centr_stones):
    solution = solve(board, centr_stones, 0, set())
    f=open(sys.argv[3], "w")
    if solution:
        #print(solution)
        #board.saveImage("stone-{}-{}-{}.png".format(StoneColor,p,q))
        for p in board.board:
           for q in board.board[p]:
              f.write("{} {} {}\n".format(p,q,board.board[p][q]))
              #print("{} {} {}\n".format(p,q,board.board[p][q]))
              #board.saveImage("stone-{}-{}-{}.png".format(p,q,board.board[p][q]))
        
    else:
        f.write("NOSOLUTION")
        #print("NOSOLUTION")
    f.close()

find_solution(board, centr_stones)