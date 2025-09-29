import numpy as np
import random
import cv2 as cv

def randomBinaryDigit():
    return random.choice([0,1])

def getNext():
    return random.choice([1,2])

def maze_to_image(maze, block_size=20):
    # Assuming 'arr' contains your maze
    # Convert 1 (wall) -> black (0), and 0 (path) -> white (255)
    # Scale up the maze by repeating each element `block_size` times in both dimensions
    maze_img = np.kron(maze, np.ones((block_size, block_size), dtype=np.uint8))
    
    # Convert 1s to 0 (black) and 0s to 255 (white) for image representation
    maze_img = np.where(maze_img == 1, 0, 255).astype(np.uint8)
    
    return maze_img

def generate_maze(ROWS, COLUMNS):
    arr = np.zeros((ROWS,COLUMNS), dtype= int)

    for x in range(ROWS):
        for y in range(COLUMNS):
            if x == 0:
                arr[x][y]= 1

            if x== ROWS - 1:
                arr[x][y]= 1

            if y == 0:
                arr[x][y]= 1

            if y == COLUMNS -1:
                arr[x][y]= 1

            if arr[x][y] == 0:
                arr[x][y] = randomBinaryDigit()

    arr[1][1] = 0
    arr[ROWS-2][COLUMNS -2] = 0

    for times in range(2):
        for x in range(ROWS -2):
                for y in range(COLUMNS -2):
                    if (x + 2 < ROWS) and (y + 2 < COLUMNS) and arr[x+1][y+2] == 1 and arr[x+2][y+1] == 1:
                        next_ = getNext()

                        if next_ == 1:
                            r = 2
                        else: 
                            r = 1

                        xn = x + next_
                        yn = y + r

                        if xn == 0 or xn == (ROWS -1) or yn == 0 or yn == (COLUMNS -1):
                            continue
                        else:
                            arr[xn][yn] = 0
                            
    return arr


# Example usage:
arr = generate_maze(20,20)
maze_image = maze_to_image(arr, block_size=20)

# Show the maze image using OpenCV
print(arr)
cv.imshow("Maze", maze_image)
cv.waitKey(0)
cv.destroyAllWindows()

# Optionally save the image
cv.imwrite('maze_image.png', maze_image)

