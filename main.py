import random

def genMatrix(int length):
    int i = 0
    array2d = []
    #populate 2d array
    while i < length:
        tempArray = []
        j = 0
        #populate single array
        while j < length:
            #get a num from 1-9 and randomly choose if positive or negative, append afterwards
            randNum = random.randrange(1,9) * random.randrange(-1,1,2)
            tempArray.append(randNum)
            j++
        array2d.append(tempArray)
        i++
    print(array2d)
    return(array2d)

def mss(int matrix):
    result = []
    matLen = length(matrix[0])
    int i = 0
    while i < matLen:
        int j = 0
        #do kadane algo in one column
        int currentMax = -10
        int totalMax = -10
        currentCol = matrix[i]
        #start checking thru every element to update current and total max
        while j < matLen:
            currentVal = currentCol[j]
            totalMax = max(currentVal, currentVal + totalMax)
            currentMax = max(currentMax,totalMax)
            j++
        result.append(totalMax)
        i++
    print(result)


def main:
    mss(genMatrix(3))

