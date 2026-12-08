import string
import re

def importData():
    with open('test_input.txt') as input_file:
        inputDataArray = input_file.readlines()
    cleanInputDataArray = []
    for line in inputDataArray:
        cleanInputDataArray.append(line.replace("\n", ""))
    return cleanInputDataArray

def calculateSolution(inputDataArray):

    locationDict = {}
    text = "ABC is -91,+640 from DEF"

    while 'X' not in locationDict.keys():
        unsolvableLines = []
        for line in inputDataArray:
            if not (updateLine(line, locationDict)):
                unsolvableLines.append(line)
        inputDataArray = unsolvableLines
    
    #print(locationDict)

    return locationDict['X']

def updateLine(line, locationDict):

    #standard match
    pattern = r"(?P<source>\w+) is at (?P<x>[+-]?\d+),(?P<y>[+-]?\d+)"
    match = re.search(pattern, line)
    if match:
        matchDict = match.groupdict()
        locationDict[matchDict['source']] = (int(matchDict['x']), int(matchDict['y']))
        #print(match.groupdict())
        return True
    
    #is x from x match
    pattern = r"(?P<source>\w+) is (?P<x>[+-]?\d+),(?P<y>[+-]?\d+) from (?P<target>\w+)"
    match = re.search(pattern, line)
    if match:
        matchDict = match.groupdict()
        if ( matchDict['target'] in locationDict.keys() ):
            targetPosition = locationDict[matchDict['target']]
            newX = targetPosition[0] + int(matchDict['x'])
            newY = targetPosition[1] + int(matchDict['y'])
            locationDict[matchDict['source']] = (newX, newY)
            return True
        elif ( matchDict['source'] in locationDict.keys() ):
            targetPosition = locationDict[matchDict['source']]
            newX = targetPosition[0] - int(matchDict['x'])
            newY = targetPosition[1] - int(matchDict['y'])
            locationDict[matchDict['target']] = (newX, newY)
            print('match')
            return True
    
    #is between x and y match
    pattern = r"(?P<source>\w+) is between (?P<first>\w+) and (?P<second>\w+)"
    match = re.search(pattern, line)
    if match:
        matchDict = match.groupdict()
        if ( matchDict['first'] in locationDict.keys() ):
            if ( matchDict['second'] in locationDict.keys() ):
                firstPosition = locationDict[matchDict['first']]
                secondPosition = locationDict[matchDict['second']]
                newX = int( (firstPosition[0] + secondPosition[0] ) /2)
                newY = int( (firstPosition[1] + secondPosition[1] ) /2)
                locationDict[matchDict['source']] = (newX, newY)
                return True
    
    return False
    

if __name__ == '__main__':
    print(calculateSolution(importData()))