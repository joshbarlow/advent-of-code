import string
import operator
import re
import math

def importData():
    with open('test_input.txt') as input_file:
        inputDataArray = input_file.readlines()
    cleanInputDataArray = []
    for line in inputDataArray:
        cleanInputDataArray.append(line.replace("\n", ""))
    return cleanInputDataArray

def calculateSolution(inputDataArray):

    instructionsLists = []
    testList = [0,1,2,3,4,5,6]

    # one instruction
    for x in len(testList):
        testList.append(testList[x])
    
    # two instructions
    for x in len(testList):
        firstInstruction = testList[x]
            
        

    # three instructions
    for x in len(testList):
        testList.append(testList[x])

    total = 0 

    for line in inputDataArray:
        ordered_matches = re.findall(r"\[([^\]]+)\]", line)

        value = 0

        for instruction in ordered_matches:
            value = computeInstruction(value, instruction)

        print(ordered_matches)
        print(value)
        total += value

    return total

def computeInstruction(input, instruction):

    # [9] [*9] [/2] [1->9] [oct] [bksp]
    output = 0

    if (instruction == 'bksp'):
        #delete
        if (len(str(input)) == 1):
            output = 0
        else:
            output = int(str(input)[:-1])
        print('delete')
        
    elif (instruction == 'oct'):
        output = int(str(oct(input))[2:])
        print('oct')
    elif (instruction[:1] == '*'):
            #multiply
            multiplyValue = int(instruction[1:])
            output = input * multiplyValue
            print('multiply')
    elif (instruction[:1] == '/'):
            divideValue = float(instruction[1:])
            output = math.floor((1.0 * input) / divideValue)
            print('divide')
    elif ('->' in instruction):
            splitinstruction = instruction.split('->')
            output = int(str(input).replace(splitinstruction[0], splitinstruction[1]))
            print('split')
    else:
        if (input == 0):
            output = int(instruction)
        else:
            output = int( str(input) + str(instruction))
        print( 'append number')

    return output

if __name__ == '__main__':
    print(calculateSolution(importData()))