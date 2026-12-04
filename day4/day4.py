orderedList = ['r','o','y','g','b','v']
missingCount = 0

with open("test.txt", "r", encoding="utf-8") as file:
    lines = [line.rstrip() for line in file]

# find how many do not have a missing '?' symbol
for line in lines:
    if "?" in line:
        #call FindPatternWithMissing() here
        continue
    else:
        print(f"\n{line}")
        #call FindPatternNoMissing() here
        missingCount+=1
print(f"There are {missingCount} lines with no Missing Symbols\n")

def FindPatternNoMissing():
    for line in line:
        if "?" in line:
            continue
        else:
            order=""

#cut off leading and trailing ?'s
#create new string
#index mod len(possibleAnswer)
#if more than one char, possible answer = 2 char length ##
#if ? or index matches: continue
#if ### is possible, break

