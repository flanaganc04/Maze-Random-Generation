import cv2 as cv
import numpy as np
import random

class Maze:
    def __init__(self, rows, columns):
        self.ROWS = rows
        self.COLUMNS = columns
        self.arr = np.zeros((self.ROWS, self.COLUMNS), dtype=int)
        self.generate_maze()
        self.finish_pos = (self.ROWS - 2, self.COLUMNS - 2)  # Finish block position

    def randomBinaryDigit(self):
        return random.choice([0, 1, 1, 1])

    def getNext(self):
        return random.choice([1, 2])

    def generate_maze(self):
        for x in range(self.ROWS):
            for y in range(self.COLUMNS):
                if x == 0 or x == self.ROWS - 1 or y == 0 or y == self.COLUMNS - 1:
                    self.arr[x][y] = 1
                elif self.arr[x][y] == 0:
                    # i think adding the additional 0's makes the map too open
                    # self.arr[x][y] = self.randomBinaryDigit()
                    self.arr[x][y] = 1
        print(self.arr)
        self.arr[1][1] = 0  # Start point
        self.arr[self.ROWS - 2][self.COLUMNS - 2] = 0  # End point

        for x in range(self.ROWS - 2):
            for y in range(self.COLUMNS - 2):
                if (x + 2 < self.ROWS) and (y + 2 < self.COLUMNS) and \
                    self.arr[x + 1][y + 2] == 1 and self.arr[x + 2][y + 1] == 1:

                    next_ = self.getNext()
                    r = 2 if next_ == 1 else 1
                    xn, yn = x + next_, y + r

                    if xn != 0 and xn != (self.ROWS - 1) and yn != 0 and yn != (self.COLUMNS - 1):
                        self.arr[xn][yn] = 0

    def get_maze(self):
        return self.arr

    def maze_to_image(self, player_pos=None, block_size=10):
        # Scale up the maze by repeating each element block_size times in both dimensions
        maze_img = np.kron(self.arr, np.ones((block_size, block_size), dtype=np.uint8))

        # Convert 1s to 0 (black) and 0s to 255 (white)
        maze_img = np.where(maze_img == 1, 0, 255).astype(np.uint8)

        # Convert grayscale maze to a 3-channel BGR image
        maze_img = cv.cvtColor(maze_img, cv.COLOR_GRAY2BGR)

        if player_pos:
            player_x, player_y = player_pos
            start_x, start_y = player_x * block_size, player_y * block_size
            maze_img[start_x:start_x + block_size, start_y:start_y + block_size] = (0, 0, 255)  # Red square for player

        # Highlight the finish block
        finish_x, finish_y = self.finish_pos
        finish_x, finish_y = finish_x * block_size, finish_y * block_size
        maze_img[finish_x:finish_x + block_size, finish_y:finish_y + block_size] = (0, 255, 0)  # Green square for finish line

        return maze_img


# Initialize maze and player
maze = Maze(32, 60)
player_pos = [1, 1]  # Start position of player

# Movement functions
def move_player(key, player_pos, maze):
    x, y = player_pos
    if key == ord('w') and x > 0 and maze.get_maze()[x-1][y] == 0:  # Move up
        x -= 1
    elif key == ord('s') and x < maze.ROWS - 1 and maze.get_maze()[x+1][y] == 0:  # Move down
        x += 1
    elif key == ord('a') and y > 0 and maze.get_maze()[x][y-1] == 0:  # Move left
        y -= 1
    elif key == ord('d') and y < maze.COLUMNS - 1 and maze.get_maze()[x][y+1] == 0:  # Move right
        y += 1
    return [x, y]

# Main loop for traversing the maze
while True:
    maze_image = maze.maze_to_image(player_pos, block_size=20)
    cv.imshow("Maze with Player", maze_image)

    # Wait for a keypress and move the player
    key = cv.waitKey(0)

    if key == 27:  # ESC key to quit
        break
    
    player_pos = move_player(key, player_pos, maze)

    # Check if player reached the finish line
    if tuple(player_pos) == maze.finish_pos:
        print("You reached the finish line!")
        break

cv.destroyAllWindows()
