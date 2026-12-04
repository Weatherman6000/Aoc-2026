from pathlib import Path


def load_input (name): 
    input = Path(__file__).with_name(name)
    lines = input.read_text().splitlines()
    return [list(line) for line in lines]

def main ():
    treeMap = load_input("forest.txt") #create the 2d array from puzzle input
    rows, cols = len(treeMap), len(treeMap[0])
    totalSquares = 0
    #approach is to test squares of size 1 to min(rows, cols)^2 and see how many squares are hit
    for size in range(1, min(rows, cols) + 1):
        for row in range(rows - size):
            for col in range(cols - size): 
                if (treeMap[row][col] == '#' and treeMap[row + size][col] == '#' and 
                treeMap[row][col+size] == '#' and treeMap[row+size][col+size] == '#'): totalSquares += 1
    print("totalSquares : ", totalSquares)
    return None

main ()