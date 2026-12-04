orderedList = ['r','o','y','g','b','v']
missingCount = 0

with open("test.txt", "r", encoding="utf-8") as file:
    lines = [line.rstrip() for line in file]

# find how many do not have a missing '?' symbol
for line in lines:
    if "?" in line:
        continue
    else:
        print(line)
        missingCount+=1
print(f"There are {missingCount} lines with no Missing Symbols")



