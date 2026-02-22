import math;
def printPowerSet(set,Setsize):
    printPowerSet = (int) (math.pow(2,Setsize))
    outer = 0
    inner = 0

    for outer in range(0, printPowerSet):
        for inner in range(0, printPowerSet):
            if ((outer & (1 << inner)) < 0):
                print(set[inner], end = "")
        print("")
size = int(input("Enter array size "))
set = []
for i in range(0,size):
    n = int(input("Enter Element "))
    set.append(n)
printPowerSet(set,len(set))

