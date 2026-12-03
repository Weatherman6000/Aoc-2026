from pathlib import Path


def distanceTraveled(mappings, sum, waypointList):
    current = 'r'
    for next in waypointList: 
        if next == current: sum += 6 
        else: 
            sum += ((mappings[next] - mappings[current]) % 6)
            current = next
    return sum 
    
def load_input () : 
    input_path = Path(__file__).with_name("waypoint.txt")
    return input_path.read_text()

def main ():
    waypointList = load_input ()
    sum = 0
    mappings = {'r' : 0, 
     'o' : 1, 
     'y' : 2,
     'g' : 3,
     'b' : 4,
     'v' : 5
    }
    print("Total distance traveled is: ", distanceTraveled(mappings, 0, waypointList))
    return distanceTraveled(mappings, 0, waypointList)
    
main () 