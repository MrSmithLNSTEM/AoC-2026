totalTreeCount = 0

with open("day3.txt", "r", encoding="utf-8") as file:
    lines = [line.rstrip() for line in file]
print("Scanning for Tree Squares\n")


def FindSquare():
    global totalTreeCount
    #identify x,y coordinates
    x = linesIndex
    y = index    

    #find next tree (#) at index++ until end of line
    # print(lines[x][y:])
    # print(lines[x][y+1:])
    for nextTree, i in enumerate(line):
        if nextTree <= y:
            continue
        elif i == "#": 
            print(f"Second Tree at Line: {linesIndex+1}, Index: {nextTree}")
            distanceBetween = nextTree-y
            print(f"Distance Between: {distanceBetween}")

            if (x+distanceBetween>=len(lines) or y+distanceBetween>=len(line)):
                continue
            elif (lines[x][y]=="#" and lines[x][y+distanceBetween]=="#" and lines[x+distanceBetween][y]=="#" and lines[x+distanceBetween][y+distanceBetween]=="#"):
                totalTreeCount+=1
   


#find indexes of trees
for linesIndex, line in enumerate(lines):
    #determine if to skip
        for index, i in enumerate(line):
            if i == "#":
                print(f"Line: {linesIndex+1}, Index: {index}")
                #run find square function
                FindSquare()


print(f"Total Tree Count: {totalTreeCount}")