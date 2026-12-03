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

    gridDict = {}
    x_length = len(inputDataArray[0])
    y_length = len(inputDataArray)
    squareCount = 0

    for y in range(y_length):
        y_position = y
        for x in range(x_length):
            #print(inputDataArray[y][x])
            gridDict[(x,y)] = inputDataArray[y][x]

    #print(gridDict)

    # iterate through the rows/columns and check squares..
    for y in range(y_length):
        y_position = y
        for x in range(x_length):
            x_position = x
            #print(f'xposition: {x}')
            if (gridDict.get((x,y), '.') == '#'):
                #print(gridDict.get((x,y), '.'))
                if (x == x_length-1):
                    #print('end of line')
                    break
                if (y == y_length-1):
                    #print('end of line')
                    break
                #print(f'checking range: {range(x+1, x_length)}')
                for xpos in range(x+1, x_length):
                    dist = xpos - x
                    #print(f'checking {xpos},{y}..')
                    if (gridDict.get((xpos,y), '.') == '#'):
                        if (gridDict.get((xpos,y+dist), '.') == '#'):
                            if (gridDict.get((x,y+dist), '.') == '#'):
                                squareCount += 1
                                #print('Match!')

    return squareCount

if __name__ == '__main__':
    print(calculateSolution(importData()))