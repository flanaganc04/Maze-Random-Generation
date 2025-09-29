import cv2 as cv
import numpy as np
import random

class Map:
    def __init__(self, rows, columns):
        self.ROWS = rows
        self.COLUMNS = columns
        self.arr = np.zeros((self.ROWS, self.COLUMNS), dtype=int)
        self.generate_Map()
        self.finish_pos = (self.ROWS - 2, self.COLUMNS - 2)  # Finish block position

    def randomBiomeDigit(self):
        return random.choice([0, 1, 2, 3])

    def getNext(self):
        return random.choice([1, 2])

    def generate_Map(self):
        for x in range(self.ROWS):
            for y in range(self.COLUMNS):
                if x == 0 or x == self.ROWS - 1 or y == 0 or y == self.COLUMNS - 1:
                    self.arr[x][y] = 0
                elif self.arr[x][y] == 0:
                    self.arr[x][y] = self.randomBiomeDigit()

        self.arr[1][1] = 0  # Start point
        self.arr[self.ROWS - 2][self.COLUMNS - 2] = 0  # End point

        # for times in range(2):
        #     for x in range(self.ROWS - 2):
        #         for y in range(self.COLUMNS - 2):
        #             if (x + 2 < self.ROWS) and (y + 2 < self.COLUMNS) and \
        #                self.arr[x + 1][y + 2] == 1 and self.arr[x + 2][y + 1] == 1:

        #                 next_ = self.getNext()
        #                 r = 2 if next_ == 1 else 1
        #                 xn, yn = x + next_, y + r

        #                 if xn != 0 and xn != (self.ROWS - 1) and yn != 0 and yn != (self.COLUMNS - 1):
        #                     self.arr[xn][yn] = 0

    def get_map(self):
        return self.arr

    def map_to_image(self, player_pos=None, block_size=20):
        # Scale up the map by repeating each element block_size times in both dimensions
        map_img = np.kron(self.arr, np.ones((block_size, block_size), dtype=np.uint8))

        # # Convert biomes to colors (for example: 0->white, 1->gray, 2->light gray, 3->dark gray)
        # colors = {
        #     0: (255, 255, 255),  # White for empty space
        #     1: (192, 192, 192),  # Light gray for biome 1
        #     2: (128, 128, 128),  # Gray for biome 2
        #     3: (64, 64, 64)      # Dark gray for biome 3
        # }

        colors = {
            0: (255, 0, 0),    # Blue for biome 0
            1: (0, 255, 0),    # Green for biome 1
            2: (0, 255, 0), # White for biome 2
            3: (0, 255, 0)  # Sandy/Creme for biome 3
        }
        map_img_color = np.zeros((map_img.shape[0], map_img.shape[1], 3), dtype=np.uint8)

        for biome, color in colors.items():
            map_img_color[map_img == biome] = color

        if player_pos:
            player_x, player_y = player_pos
            start_x, start_y = player_x * block_size, player_y * block_size
            map_img_color[start_x:start_x + block_size, start_y:start_y + block_size] = (0, 0, 255)  # Red square for player

        # Highlight the finish block
        finish_x, finish_y = self.finish_pos
        finish_x, finish_y = finish_x * block_size, finish_y * block_size
        map_img_color[finish_x:finish_x + block_size, finish_y:finish_y + block_size] = (0, 255, 0)  # Green square for finish line

        return map_img_color
    
# Example usage:
map = Map(32, 50)
map_image = map.map_to_image(player_pos=(1, 1), block_size=20)

# Show the map image using OpenCV
cv.imshow("Map with Player and Finish Line", map_image)
cv.waitKey(0)
cv.destroyAllWindows()

# Optionally save the image
cv.imwrite('map_image.png', map_image)