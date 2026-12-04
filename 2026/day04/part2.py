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

    combinedInstructions = ''
    for line in inputDataArray:
        combinedInstructions = combinedInstructions + line

    combinedArray = [combinedInstructions]
    instruction_count = 0

    for line in combinedArray:

        line_length = len(line)
        #print(line)
        currentSolutionLength = line_length

        for length in range(1,line_length):
            chunks = [line[i : i + length] for i in range(0, len(line), length)]
            #print(chunks)

            matchPattern = chunks[0]
            matchPatternLen = len(matchPattern)
            matches = True

            for chunk in chunks:
                chunkLen = len(chunk)
                for char in range(chunkLen):
                    if (matchPattern[char] == chunk[char]):
                        continue
                    elif (matchPattern[char] == '?'):
                        #matchPattern[char] = chunk[char]
                        matchPattern = matchPattern[:char] + chunk[char] + matchPattern[char + 1 :]
                        continue
                    elif ('?' == chunk[char]):
                        continue
                    else:
                        matches = False
                        break

            if (matches == False):
                matchPatternLen = line
            
            #print(f"matches: {matches}, {matchPatternLen}")
            if matches:
                currentSolutionLength = matchPatternLen
                break

        instruction_count += currentSolutionLength
        
        #print(f'solution: {instruction_count}')
        #print(' ============== ')

    return instruction_count

if __name__ == '__main__':
    print(calculateSolution(importData()))