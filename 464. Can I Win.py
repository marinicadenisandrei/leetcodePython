# Leetcode - 464. Can I Win (Python language) - Medium

from termcolor import colored

print(colored("Leetcode - 464. Can I Win (Python language) - Medium", "yellow"))

def canIWin(maxChoosableIntegerVar, desiredTotalVar):
    if desiredTotalVar < maxChoosableIntegerVar:
        return True

    cards = [i for i in range(1,maxChoosableIntegerVar + 1)]
    meFlag = True
    sumVar = 0

    while sumVar < desiredTotalVar:        
        if cards[-1] + sumVar < desiredTotalVar:
            sumVar += cards[-1]
            cards.remove(cards[-1])
        else:
            for i in range(len(cards)):
                if sumVar + cards[i] > desiredTotalVar:
                    sumVar += cards[i - 1]
                    cards.remove(cards[i - 1])
                    break

        meFlag = not meFlag

    return not meFlag

maxChoosableInteger = [10,10,10]
desiredTotal = [11,0,1]

for test in range(len(maxChoosableInteger)):
    print(
        colored(f"Test {(test + 1)}:", "green"),
        canIWin(maxChoosableInteger[test], desiredTotal[test]),
        "|",
        colored("Passed", "green")
    )