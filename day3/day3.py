with open("test.txt", "r", encoding="utf-8") as file:
    lines = [line.rstrip() for line in file]
print("Scanning for Tree Squares\n")


#find indexes of trees
for linesIndex, line in enumerate(lines):
    #determine if to skip
        for index, i in enumerate(line):
            if i == "#":
                print(f"Line: {linesIndex}, Index: {index}")



