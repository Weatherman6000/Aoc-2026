from pathlib import Path


def distanceTraveled(mappings, sum, waypointList):
    current = 'r'
    for next in waypointList: 
        if next == current: sum += 6 
        else: 
            sum += ((mappings[next] - mappings[current]) % 6)
            current = next
    return sum 

def farthest(mappings, sum, waypointList):  
    curr = 'r' # start on r always
    freqWP = {} #create frequency list (waypoint : frequency)
    for c in waypointList: 
        freqWP[c] = freqWP.get(c, 0) + 1
    
    while len(freqWP) > 0: #approach is to use up all of one waypoint at once then delete it
        largest = next(iter(freqWP)) #waypoint with largest distance from current
        for wp in freqWP:
            if wp == curr: 
                largest = wp 
                break
            elif ((mappings[wp] - mappings[curr]) % 6) > ((mappings[largest] - mappings[curr])%6): 
                largest = wp
        if largest == curr: sum += 6 * freqWP[largest]
        else: 
            sum += ((mappings[largest]-mappings[curr])%6) 
            sum += 6 * (freqWP[largest]-1) #multiply the distance by the frequency in freqWP 
        del freqWP[largest]  
        curr = largest 
    return sum

def load_input (name): 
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
    print("Farthest distance is : ", farthest(mappings, 0, waypointList))
    return None 

    
main () 