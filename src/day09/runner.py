from src.day09.grid import Grid
from src.day09.point import Point
from src.utility.reader import Reader

class Day09:
    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def day(_):
        return 9

    def puzzle1(self):
        grid = self.__data()
        return grid.largest_red_area()

    def puzzle2(self):
        grid = self.__data()
        return grid.largest_redgreen_area()


    # -----------------------------------------------------
    # Private Methods
    # -----------------------------------------------------

    def __data(self):
        lines = Reader().to_lines("src/day09/data/input.txt")
        points = []
        for line in lines:
            coords = [int(x) for x in line.split(",")]
            point  = Point(coords[0], coords[1], "+")
            points.append(point)
        return Grid(points)
