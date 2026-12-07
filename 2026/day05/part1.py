import string
import operator
import re

def importData():
    with open('test_input.txt') as input_file:
        inputDataArray = input_file.readlines()
    cleanInputDataArray = []
    for line in inputDataArray:
        cleanInputDataArray.append(line.replace("\n", ""))
    return cleanInputDataArray

def calculateSolution(inputDataArray):

    instruction_count = 0

    for line in inputDataArray:
        ordered_matches = re.findall(r"\[([^\]]+)\]", line)
        print(ordered_matches)

    return 0

def computeInstruction(input, instruction):

    # [9] [*9] [/2] [1->9] [oct] [bksp]

    if (instruction == 'bksp'):
        #delete
        print('delete')
    elif (instruction == 'oct'):
        #oct
        print('oct')
    elif (instruction[:1] == '*'):
            #multiply
            print('multiply')
    elif (instruction[:1] == '/'):
            #multiply
            print('multiply')
    elif ('->' in instruction):
            #multiply
            print('multiply')
    else:
         print( 'add number')
    



    return 0

if __name__ == '__main__':
    print(calculateSolution(importData()))