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

    #print('=================================================')
    gridDict = {}
    x_length = len(inputDataArray[0])
    y_length = len(inputDataArray)
    squareCount = 0

    for y in range(y_length):
        y_position = y
        for x in range(x_length):
            #print(inputDataArray[y][x])
            gridDict[(x,y)] = inputDataArray[y][x]

    #print(f'xlen, ylen = {x_length}, {y_length}')
    #print(f'4,1 == {gridDict[(4,1)]}')

    # iterate through the rows/columns and check squares..
    for y in range(y_length):
        y_position = y
        for x in range(x_length):
            x_position = x
            #print(f'xposition: {x}')
            if (gridDict.get((x,y), '.') == '#'):
                #print(gridDict.get((x,y), '.'))

                #print(f'checking x range: {list(range(x+1, x_length+1))}')
                #print(f'checking y range: {list(range(y, y_length+1))}')
                for xpos in range(x+1, x_length+1):
                    for ypos in range(y, y_length):
                        distx = xpos - x
                        disty = ypos - y
                        #print(f'checking {xpos},{ypos}..')
                        if (gridDict.get((xpos,ypos), '.') == '#'):
                            xposnew = xpos - disty
                            yposnew = ypos + distx
                            if (gridDict.get((xposnew,yposnew), '.') == '#'):
                                xposnew = xposnew - distx
                                yposnew = yposnew - disty
                                if (gridDict.get((xposnew,yposnew), '.') == '#'):
                                    squareCount += 1
                                    #print('Match!')

    return squareCount

if __name__ == '__main__':
    print(calculateSolution(importData()))