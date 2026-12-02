puzzleInput = "bbgorbobbobvbbrgrvrroovoovvgggooovbogboobvoogroorrvbgborgrorroogboobvoboroovrobbovgbovrborooroboorobgoorrbbvoobboogrrvbrgbvoboogbvbvrboroogovrgggrorgbooogboogrrovooovbbogvorbgobgrvggbogbvorvvgbbboborbbgovroogoogoorgoovgbgbvrorrorbovrogrgvrrooogoooggvoovovborgogroboorbbgggrooroorrorbgobrbrgbbogbrbogrrorgrvrroovvbbobgbogoorggborooooogbgvrbobbooovrgrbvrorgovbovbgbvggrogrrbgovvrgbovorvgbgovoooogrobggbrvgrrgrobgorbrvoogrogooboobrrgobbrbgoorvbrogvbgrbbbbgbobgbbgovbvogorbbboobvvvooobrogvgovvboggrrvborobrbrgrrrrgrrggobgbobbggroorogoobrbbrbobbbbggrgorooggrgroorobbrgvrorbbbbovbrgrbroogoobobbboggvobrrobrovgvrbvgroorgbgogovrorbvvbobbbobvggrrborgbrvovvvgvorbobgboobbbbgoorboggrobrbrggvgrbvbgbvvrggobvoororobgbvrgbgbbooooobbooborrogggorovgbbobgbbvrggovogobboobgrrrbbgborbbrvgrbbvvvbgbrvooooororobobvgrovogvrvogoogbvoobrgrovboobrbgovboboboobgbvvoorbogbggbbvrovrgggovrbovogggovbggboobbbgggrobobgobbvoorborbooogvbvvgbgrogrrrbobggvvgoorrvrooobroboroorobgbogrgorbgvbgogogvboooobrrrrogrggrvrbovobogbvoboogovbbrobobbggv"
testInput = "vvvvvv"
samplePattern = ["r","o","y","g","b","v"]

def DistanceTo(inputList):
    currentSpace = "r"
    moveDistance = 0
    for character in inputList:
        newSpace = character
        #compare to pattern
        tempDistance = samplePattern.index(character) - samplePattern.index(currentSpace)
        if(tempDistance < 0):
            tempDistance+=6
        if(tempDistance == 0):
            moveDistance += 6
        moveDistance += tempDistance
        currentSpace = newSpace
        
    print(moveDistance)
DistanceTo(puzzleInput)


#find the next furthest point and sort the list
testInput = "roygbvroygbvroygbv"
sortThisList = []
sortedList = []
for i in puzzleInput:
    sortThisList.append(i)
print(sortThisList)
#sort by our dictionary
sortedList = sorted(sortThisList, key=samplePattern.index)
#turn the list around so longest distance comes first
sortedList.reverse()
#move all r's to the front
count = sortedList.count('r')
for i in range(count):
    sortedList.insert(0, sortedList.pop())
print(sortedList)
DistanceTo(sortedList)

