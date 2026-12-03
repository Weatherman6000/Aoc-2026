from pathlib import Path


def distanceTraveled(mappings, sum, waypointList):
    current = 'r'
    for next in waypointList: 
        if next == current: sum += 6 
        else: 
            sum += ((mappings[next] - mappings[current]) % 6)
            current = next
    return sum 
    
def load_input (name) : 
    input_path = Path(__file__).with_name(name)
    return input_path.read_text()

def runTestCases(mappings, sum):
    #Test 1: Should sum to 6 
    test1 = load_input ("sanitycheck1.txt")
    print("Total distance traveled = ", distanceTraveled(mappings, sum, test1))
    #Test 2: Should sum to 24 
    test2 = load_input ("sanitycheck2.txt")
    print("Total distance traveled = ", distanceTraveled(mappings, sum, test2))
    return None

def main ():
    waypointList = load_input ("waypoint.txt")
    sum = 0
    mappings = {'r' : 0, 
     'o' : 1, 
     'y' : 2,
     'g' : 3,
     'b' : 4,
     'v' : 5
    }
    runTestCases(mappings, 0)
    print("Total distance traveled is: ", distanceTraveled(mappings, 0, waypointList))
    return distanceTraveled(mappings, 0, waypointList)
    
main () 