#merry christmas!!
num1 = 1
num2 = 2
num3 = 3

count = 0
highScore = 0


#read file
with open("day1.txt", "r", encoding="utf-8") as file:
    lines = [line.rstrip() for line in file]

#FOUND 742,373,367
# for line in lines:
#     tempNum = line
#     count = 0
#     if line == num1 or line == num2 or line == num3:
#         continue
#     for line in lines:
#         if line == tempNum:
#             count+=1
#     if count >= highScore:
#         highScore = count
#         num1 = tempNum
#     elif count >= secondHighest:
#         secondHighest = count
#         num2 = tempNum
#     elif count > thirdHighest:
#         thirdHighest = count
#         num3 = tempNum

# print(num1 + " showed up " + str(highScore) + " times")
# print(num2 + " showed up " + str(secondHighest) + " times")
# print(num3 + " showed up " + str(thirdHighest) + " times")
    
# print(int(num1)*int(num2)*int(num3))



#USED TO DEBUG.
#found 361 - NOT 367
for line in lines:
    tempNum = line
    count = 0
    if line == "742" or line == "373":
        continue
    for line in lines:
        if line == tempNum:
            count+=1
    if count >= highScore:
        highScore = count
        num1 = tempNum
print("next highest: " + str(num1))

#Find Least Common by finding the number of numbers and getting their counts
numNums = []
for line in lines: 
    tempNum = line
    if tempNum in numNums:
        continue
    numNums.append(tempNum)
print(numNums)

#find count from both
numTimes = []
for i in range(len(numNums)):
    count = 0
    for line in lines:
        if line == numNums[i]:
            count+=1
    numTimes.append(count)
print(numTimes)

#pop from list highest nums
while(len(numTimes)>3):
    nextHighest = 0
    for i in range(len(numNums)):
        if(numTimes[i]>nextHighest):
            nextHighest=numTimes[i]
            index = i
    numTimes.pop(index)
    numNums.pop(index)
print("\n\nTHE 3 SMALLEST ARE:")
print(numNums)
print(numTimes)
product = int(numNums[0]) * int(numNums[1]) * int(numNums[2])
print("Which Comes out to: " + str(product))

#--------------------------------------CREATED AFTER GOLD STAR TO CLEAN UP V1 -------------------------------------
#Find Least Common by finding the number of numbers and getting their counts
numNums = []
for line in lines: 
    tempNum = line
    if tempNum in numNums:
        continue
    numNums.append(tempNum)

#find count from both
numTimes = []
for i in range(len(numNums)):
    count = 0
    for line in lines:
        if line == numNums[i]:
            count+=1
    numTimes.append(count)

#pop from list highest nums
while(len(numTimes)>3):
    nextHighest = 100
    for i in range(len(numNums)):
        if(numTimes[i]<nextHighest):
            nextHighest=numTimes[i]
            index = i
    numTimes.pop(index)
    numNums.pop(index)
print("\nTHE FINAL 3 LARGEST ARE:")
print(numNums)
print(numTimes)
product = int(numNums[0]) * int(numNums[1]) * int(numNums[2])
print("Which Comes out to: " + str(product) + "\n")