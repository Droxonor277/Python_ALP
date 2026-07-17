
import base


def transform_stone_part(stones,stone1):
      ee,uu = stone1
      #print(ee,uu)
      pp,qq = stones
      #print(pp,qq)
      pp -= ee
      qq -= uu
      return [pp,qq]


def center_stones(stones):
   centered_stone = []
   centered_stones = []
   stonecolor = -1
   for i in range(len(stones)):
      stonecolor += 1
      for k in range(len(stones[i])):
         x = transform_stone_part(stones[stonecolor][k],stones[stonecolor][0])
         centered_stone.append(x)
      centered_stones.append(centered_stone)
      centered_stone = []
   return centered_stones


class Player(base.Board):
    def __init__(self, player, size, stones):
        base.Board.__init__(self, player, size, stones)
        self.usedStone = [False]*len(self.stones) #all stones are free to use now 
        self.stones = center_stones(self.stones)
        self.algorithmName = "Stupidly naive"

    def valid_neighbours(self, p, q):
        offsets = ([1, -2], [2, -1], [1, 1], [-1, 2], [-2, 1], [-1, -1])
        return [(p + offx, q + offy) for offx, offy in offsets]

    def is_valid_distance(self, stone):
        distance_one_occured = False
        checked = 0

        for p in self.board:
            for q in self.board[p]:
                if self.board[p][q] != self.player:
                    continue
                checked += 1
                for pos in stone:
                    sp, sq = pos
                    distance = self.distance(p, q, sp, sq)
                    if distance < 2:
                        return False
                    if (sp, sq) in self.valid_neighbours(p, q):
                        distance_one_occured = True
        if not distance_one_occured and checked > 0:
            return False                    

        return True

    def is_valid_place(self, stone):
        for pos in stone:
            p, q = pos
            if not self.inBoard(p, q) or self.board[p][q] != 0:
                return False
        return True

    def can_place_stone(self, stone):
        if not self.is_valid_place(stone):
            return False
        if not self.is_valid_distance(stone):    
            return False
        return True

    def place_stone(self, x, y):
        for i, stone in enumerate(self.stones):
                if self.usedStone[i]:
                    continue

                for rotations in range(6):
                    rotated_stone = []
                    for pos in stone:
                        for _ in range(rotations):
                            pos = self.rotateRight(*pos)
                        pos = [pos[0] + x, pos[1] + y]
                        rotated_stone.append(pos)
                    
                    if self.can_place_stone(rotated_stone):
                        self.usedStone[i] = True
                        return rotated_stone
        return None

    def move(self):
        """ return list of absolute values to board where you want to place a stone or [] if no stone can be placed 
        """
        startp, startq = self.getStartCoordinates(self.player)
        if self.board[startp][startq] == -self.player:
            return []

        if self.board[startp][startq] == 0:
            #place some stone so the coordinates (startp, startq) is occupied
            #example:
            moves = self.place_stone(startp, startq)
            if moves:
                return moves
            else:
                # THIS SHOULD NEVER HAPPEN
                #raise ValueError("WHAT")
                return []
        else:
            #place some stone anywhere according to rules
            #example:
            for p in self.board:
                for q in self.board[p]:
                    moves = self.place_stone(p, q)
                    if moves:
                        return moves
            return []
                    



if __name__ == "__main__":
    print("player")
