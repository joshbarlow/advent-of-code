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

    numberDict = {}

    for line in inputDataArray:
        if line in numberDict.keys():
            numberDict[line] += 1
        else:
            numberDict[line] = 1

    sorted_x = sorted(numberDict.items(), key=operator.itemgetter(1), reverse=True)

    return int(sorted_x[0][0]) * int(sorted_x[1][0]) * int(sorted_x[2][0])

if __name__ == '__main__':
    print(calculateSolution(importData()))