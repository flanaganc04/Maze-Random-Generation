import random
import numpy as np

def getNumb():
    return random.choice([0,1])

def getNext():
    return random.choice([1,2])


matrix = np.array([[1,1,1,1,1,1,1,1,1],
                   [1,0,0,0,0,0,0,0,1],
                   [1,0,0,0,0,0,0,0,1],
                   [1,0,0,0,0,0,0,0,1],
                   [1,0,0,0,0,0,0,0,1],
                   [1,1,1,1,1,1,1,1,1]])

ROWS = 6
COLUMNS = 9

for x in range(ROWS - 2):
    for y in range(COLUMNS - 2):
        matrix[x+1][y+1] = getNumb()

matrix[1][1] = 0
matrix[ROWS - 2][COLUMNS - 2] = 0

print('Original Matrix')
print(matrix)

for times in range(10):
    for x in range(ROWS -2):
        for y in range(COLUMNS -2):
            if matrix[x+1][y+2] == 1 and matrix[x+2][y+1] == 1:

                next = getNext()

                if getNext == 1:
                    r = 2
                else: 
                    r = 1

                xn = x + next
                yn = y + r

                if xn == 0 or xn == 5 or yn == 0 or yn == 8:
                    None
                else:
                    matrix[xn][yn] = 0
                
# bottom to top one sweep
    # for x in range(ROWS -2):
    #         for y in range(COLUMNS -2):
    #             if arr[ROWS -(x+1)][COLUMNS - (y+2)] == 1 and arr[ROWS-(x+2)][COLUMNS - (y+1)] == 1:

    #                 next_ = getNext()

    #                 if next_ == 1:
    #                     r = 2
    #                 else: 
    #                     r = 1

    #                 xn = ROWS -(x + next_)
    #                 yn = COLUMNS -(y + r)

    #                 if xn == 0 or xn == (ROWS -1) or yn == 0 or yn == (COLUMNS -1):
    #                     continue
    #                 else:
    #                     arr[xn][yn] = 0
print("Altered Matrix")
print(matrix)