totalTreeCount = 0
import math

with open("test.txt", "r", encoding="utf-8") as file:
    lines = [line.rstrip() for line in file]
print("Scanning for Tree Squares\n")


#checks for squares at 90 degree angles
def FindSquare():
    global totalTreeCount
    #identify x,y coordinates
    x = linesIndex
    y = index    
    for nextTree, i in enumerate(line):
        if nextTree <= y:
            continue
        elif i == "#": 
            # print(f"Second Tree at Line: {linesIndex+1}, Index: {nextTree}")
            distanceBetween = nextTree-y
            # print(f"Distance Between: {distanceBetween}")

            if (x+distanceBetween>=len(lines) or y+distanceBetween>=len(line)):
                continue
            elif (lines[x][y]=="#" and lines[x][y+distanceBetween]=="#" and lines[x+distanceBetween][y]=="#" and lines[x+distanceBetween][y+distanceBetween]=="#"):
                totalTreeCount+=1
                print(f"x1: {x}, y1: {y}, x2: {x}, y2: {y+distanceBetween}")


   
#checks for tilted Squares
def TiltedSquareCheck():
    global totalTreeCount
    #example1: (0,1)(1,4)(3,0)(4,3)
    #example2: (0,2)(2,4)(2,0)(4,2)
    #pattern:  (x,y)(x2, y2)(y2-y1, x)(y2, y2-y1)
    x = linesIndex
    y = index    
    y2=0
    x2=0
    # print(f"x:{x}, y:{y}")
    for nextLineDown, i in enumerate(lines):
        if nextLineDown <= x:
            continue
        x2 = nextLineDown
        for nextTreeDown, i in enumerate(lines):
            y2=nextTreeDown
            if nextTreeDown <= y:
                continue
            #start checking next Treee
            elif lines[nextLineDown][nextTreeDown] == "#":
                #if y2 found, break the loop
                break
            # print(f"Next Line Down: {nextLineDown}, Next Tree Down: {nextTreeDown}, is {lines[nextLineDown][nextTreeDown]}")
        if lines[x2][y2]=="#":
            if x2 != 0 and y2 != 0:
                if((x2+(y2-y))<=len(lines)-1):
                    if((y2-(y2-y)>=0) and y!=y2 and lines[x][y]=="#" and lines[x2][y2]=="#" and lines[x+(y2-y)][y-(x2-x)]=="#" and lines[(x+(y2-y))+(x2-x)][(y-(x2-x))+(y2-y)]=="#"):
                        totalTreeCount+=1
                        print(f"x1: {x}, y1: {y}, x2: {x2}, y2: {y2}")
                        print("yes")
                

        elif nextLineDown+1 > math.ceil(len(lines)/2):
            break

    
    #add possible tree to count
    

#find indexes of trees
for linesIndex, line in enumerate(lines):
    #determine if to skip
        for index, i in enumerate(line):
            if i == "#":
                # print(f"Line: {linesIndex+1}, Index: {index}")
                #run find square function
                FindSquare()
                TiltedSquareCheck()


print(f"Total Tree Count: {totalTreeCount}")