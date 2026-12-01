from . import part1
from . import part2
from pathlib import Path

INPUT_PATH = Path(__file__).resolve().parent / "test_input.txt"

##########
part1_solution = 186276
part2_solution = 193050
##########

def importData():
    with open(INPUT_PATH) as input_file:
        inputDataArray = input_file.readlines()
    cleanInputDataArray = []
    for line in inputDataArray:
        cleanInputDataArray.append(line.replace("\n", ""))
    return cleanInputDataArray

def test_part1():
    assert part1.calculateSolution(importData()) == part1_solution

def test_part2():
    assert part2.calculateSolution(importData()) == part2_solution
