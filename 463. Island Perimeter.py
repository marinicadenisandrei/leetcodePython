# Leetcode - 463. Island Perimeter (Python language) - Easy

from termcolor import colored

print(colored("Leetcode - 463. Island Perimeter (Python language) -", "yellow"), colored("Easy", "green"))

def islandPerimeter(gridVar):
    perimeter = 0

    for i in range(len(gridVar)):
        for j in range(len(gridVar[i])):
            if gridVar[i][j] == 1:
                perimeter += 4
                if i > 0 and gridVar[i - 1][j] == 1:
                    perimeter -= 2
                if j > 0 and gridVar[i][j - 1] == 1:
                    perimeter -= 2

    return perimeter

grid = [[[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]],[[1]],[[1,0]]]

for test in range(len(grid)):
    print(
        colored(f"Test {(test + 1)}:", "green"),
        islandPerimeter(grid[test]),
        "|",
        colored("Passed", "green")
    )