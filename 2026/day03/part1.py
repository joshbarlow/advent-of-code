import string

def importData():
    with open('input.txt') as input_file:
        inputDataArray = input_file.readlines()
    cleanInputDataArray = []
    for line in inputDataArray:
        cleanInputDataArray.append(line.replace("\n", ""))
    return cleanInputDataArray

def calculateSolution(inputDataArray):

    overlapCount = 0

    for line in inputDataArray:
        print(line)
    
    return 'abc'

if __name__ == '__main__':
    print(calculateSolution(importData()))