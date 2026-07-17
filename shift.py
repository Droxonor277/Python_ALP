def swap_stones(configuration, edge):
    configuration[edge[0]], configuration[edge[1]] = configuration[edge[1]], configuration[edge[0]]


def is_swap_possible(configuration, edge):
    return configuration[edge[0]] != 0 and configuration[edge[1]] == 0


def is_solved(configuration):
    solution = (1, 2, 3, 4, 5, 0, 0)
    for i, stone in enumerate(configuration):
        if stone != solution[i]:
            return False
    return True


best_moves = None
visited = {}
states = {}

def solve(configuration, moves, lv):
    if is_solved(configuration):
        # print("SOLUTION ", moves)
        global best_moves
        if best_moves is None or len(moves) < len(best_moves):
            best_moves = moves

    state = tuple(configuration)
    d = len(moves)
    
    if d > 15:
        return

    if state in states and states[state] < d:
        return
    states[state] = d

    if state in lv:
        return
    # print(state, moves)
    # print(configuration, moves)
    edges = {0: (1, 6), 1: (0, 2, 5), 2: (1, 3), 3: (2, 4, 6), 4: (3, 5), 5: (1, 4), 6: (0, 3)}
    for from_ in edges:
        for to in edges[from_]:
            edge = (from_, to)
            if is_swap_possible(configuration, edge):
                swap_stones(configuration, edge)
                solve(configuration, moves + [edge], lv | {state})
                swap_stones(configuration, edge)

# f = open("C:\Programs\pozice.txt", 'r')
# for line in f:
#     Values = list(map(int, line.split())) #převod na čísla 1,2,3,5,5 #zápis do 2 pole
# values = list(map(int, "4 1 2 3 5 0 0".split()))
values = list(map(int, input().split()))
solve(values, [], set())
# print(len(best_moves), best_moves)
print(" ".join([f"{m[0]}{m[1]}" for m in best_moves]))