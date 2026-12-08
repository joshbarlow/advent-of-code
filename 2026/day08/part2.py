import string
import re

def importData():
    with open('input.txt') as input_file:
        inputDataArray = input_file.readlines()
    cleanInputDataArray = []
    for line in inputDataArray:
        cleanInputDataArray.append(line.replace("\n", ""))
    return cleanInputDataArray

def calculateSolution(inputDataArray):

    seed = inputDataArray[0][6:]
    passStart = int(inputDataArray[1][16:]) + 100000000000000
    passLength = int(inputDataArray[2][17:])

    stringTargetLength = passStart + (passLength - 1)

    print( f"{seed}, {passStart}, {passLength}, target length: {stringTargetLength}")

    count = 1

    while (len(seed) < stringTargetLength):
        print(len(seed))
        seedPart = seed[count-1:(count-1)+count]
        seedPart = seedPart[::-1]
        #print(seedPart)
        seed = seed + seedPart
        #print(seed)
        count = count+1

    #print(seed)

    return seed[passStart-1:(passStart-1)+passLength]
    

if __name__ == '__main__':
    print(calculateSolution(importData()))