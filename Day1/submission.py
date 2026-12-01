from pathlib import Path

def load_input () -> list[int]:
    input_path = Path(__file__).with_name("supplyList.txt")
    lines = input_path.read_text().splitlines()
    return [int(line) for line in lines if line.strip()]
def findThreeImportant (L : list[int]) -> int:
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


def main () : 
    supplies = load_input ()
    findThreeImportant(supplies) 
    print(findThreeImportant(supplies))

main ()
