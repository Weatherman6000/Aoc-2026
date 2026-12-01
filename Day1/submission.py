from pathlib import Path

def load_input () -> list[int]:
    input_path = Path(__file__).with_name("supplyList.txt")
    lines = input_path.read_text().splitlines()
    return [int(line) for line in lines if line.strip()]

def findThreeMostImportant (L : list[int]) -> int:
    supplies = {} 
    for c in L: 
        supplies[c] = supplies.get(c, 0) + 1
    if len(supplies) < 3: return None
    mostFreqSupplies = supplies.items()
    mostFreqSupplies = sorted(mostFreqSupplies, key = lambda x : x[1], reverse = True)
    (first1, first2) = mostFreqSupplies[0] 
    (second1, second2) = mostFreqSupplies[1] 
    (third1, third2) = mostFreqSupplies[2] 
    return first1 * second1 * third1

def findThreeLeastImportant(L: list[int]) -> int: 
    things = {} 
    for s in L: 
        things[s] = things.get(s, 0) + 1
    if len(things) < 3: return None
    things = sorted(things.items(), key = lambda x: x[1])
    return things[0][0] * things[1][0] * things[2][0]

def main () : 
    supplies = load_input ()
    findThreeMostImportant(supplies) 
    print("Product of three most common items: " , findThreeMostImportant(supplies))
    findThreeLeastImportant(supplies)
    print("Product of three least common items: ", findThreeLeastImportant(supplies))

main ()
