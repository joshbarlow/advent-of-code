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

    microwaveButtons = re.findall(r"\[([^\]]+)\]", inputDataArray[0])
    total = 0
    values = set()
    screenValues = [0]

    counter = 0
    
    while screenValues:
        counter += 1
        newScreenValues = set()
        for screenValue in screenValues:
            values.add(screenValue)
            newValues = buttonPress(screenValue, values, microwaveButtons)
            for value in newValues:
                newScreenValues.add(value)
        screenValues = list(newScreenValues)
        if (counter > 1000000000):
            break
            
    total = sum(list(values))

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
        #print('delete')
        
    elif (instruction == 'oct'):
        output = int(str(oct(input))[2:])
        #print('oct')
    elif (instruction[:1] == '*'):
        #multiply
        multiplyValue = int(instruction[1:])
        output = input * multiplyValue
        #print('multiply')
    elif (instruction[:1] == '/'):
        divideValue = float(instruction[1:])
        output = math.floor((1.0 * input) / divideValue)
        #print('divide')
    elif ('->' in instruction):
        splitinstruction = instruction.split('->')
        output = int(str(input).replace(splitinstruction[0], splitinstruction[1]))
        #print('swap')
    else:
        if (input == 0):
            output = int(instruction)
        else:
            output = int( str(input) + str(instruction))
        #print( 'append number')

    return output

def buttonPress(screenValue, values, microwaveButtons):
    newValues = set()
    for button in microwaveButtons:
        passedValue = computeInstruction(screenValue, button)
        if (passedValue < 10000):
            if (passedValue not in values):
                newValues.add(passedValue)
    return newValues

def calculateInstructionCombinations(instructionLine):
    
    instructionsLists = []
    testList = ordered_matches = re.findall(r"\[([^\]]+)\]", instructionLine)

    # one instruction
    for x in range(len(testList)):
        instructionsLists.append([testList[x]])
    
    # two instructions
    for x in range(len(testList)):
        firstInstruction = testList[x]
        new_list = testList.copy()
        #new_list.pop(x)
        for y in range(len(new_list)):
            instructionsLists.append([firstInstruction, new_list[y]])

    # three instructions
    for x in range(len(testList)):
        firstInstruction = testList[x]
        new_list = testList.copy()
        #new_list.pop(x)
        for y in range(len(new_list)):
            secondInstruction = new_list[y]
            new_new_list = new_list.copy()
            #new_new_list.pop(y)
            for z in range(len(new_new_list)):
                instructionsLists.append([firstInstruction, secondInstruction, new_new_list[z]])
 
    return instructionsLists

if __name__ == '__main__':
    print(calculateSolution(importData()))