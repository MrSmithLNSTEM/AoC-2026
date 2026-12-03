with open("test.txt", "r", encoding="utf-8") as file:
    lines = [line.rstrip() for line in file]
print("Scanning for Tree Squares\n")


def FindSquare():
    #identify x,y coordinates
    x = linesIndex
    y = index    

    #find next tree (#) at index++ until end of line
    print(lines[x][y:])
    for nextTree, i in enumerate(line[index:]):
        if nextTree == 0:
                continue
        elif i == "#":
            print(f"Second Tree at Line: {linesIndex}, Index: {nextTree}")   
            x2 = linesIndex
            y2 = nextTree
            #this is where you do your check
        


#find indexes of trees
for linesIndex, line in enumerate(lines):
    #determine if to skip
        for index, i in enumerate(line):
            if i == "#":
                print(f"Line: {linesIndex}, Index: {index}")
                #run find square function
                FindSquare()


