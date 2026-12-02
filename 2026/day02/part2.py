import string
import operator

def importData():
    with open('input.txt') as input_file:
        inputDataArray = input_file.readlines()
    cleanInputDataArray = []
    for line in inputDataArray:
        cleanInputDataArray.append(line.replace("\n", ""))
    return cleanInputDataArray

def calculateSolution(inputDataArray):

    strengthOrder = 'rvbgyo'

    countsDict = {'r': 0,
                   'o': 0,
                   'y': 0,
                   'g': 0,
                   'b': 0,
                   'v': 0}
    
    newInstructions = ''

    for character in inputDataArray[0]:
        countsDict[character] += 1

    #print(countsDict)

    for character in strengthOrder:
        newInstructions = newInstructions + (character * countsDict[character])

    #print(f'New instructions: {newInstructions}')

    currentPosition = 'r'
    distanceTotal = 0
    
    posDict = {'r': 0,
               'o': 1,
               'y': 2,
               'g': 3,
               'b': 4,
               'v': 5}

    for character in newInstructions:
        #print(f'current position: {currentPosition}, next position: {character}')

        if posDict[currentPosition] < posDict[character]:
            #print('target is in current cycle')
            distance = posDict[character] - posDict[currentPosition]
            #print(f'distance: {distance}')
            distanceTotal += distance

        elif posDict[currentPosition] > posDict[character]:
            #print('target is in next cycle')
            distance = (posDict[character] + 6) - posDict[currentPosition]
            #print(f'distance: {distance}')
            distanceTotal += distance

        elif currentPosition == character:
            #print('target the same')
            distance = 6
            #print(f'distance: {distance}')
            distanceTotal += distance

        currentPosition = character

    return distanceTotal

if __name__ == '__main__':
    print(calculateSolution(importData()))