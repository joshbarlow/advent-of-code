import string
import operator

def importData():
    with open('test_input.txt') as input_file:
        inputDataArray = input_file.readlines()
    cleanInputDataArray = []
    for line in inputDataArray:
        cleanInputDataArray.append(line.replace("\n", ""))
    return cleanInputDataArray

def calculateSolution(inputDataArray):

    gridDict = {}
    x_length = len(inputDataArray[0])
    y_length = len(inputDataArray)

    for y in range(y_length):
        y_position = y
        for x in range(x_length):
            #print(inputDataArray[y][x])
            gridDict[(x,y)] = inputDataArray[y][x]

    print(gridDict)

    # iterate through the rows/columns and check squares..
    for y in range(y_length):
        y_position = y
        for x in range(x_length):
            print(inputDataArray[y][x])

    return f"x length: {x_length}, y length: {y_length}"

if __name__ == '__main__':
    print(calculateSolution(importData()))