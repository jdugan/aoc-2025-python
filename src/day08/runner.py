from src.day08.playground import Playground
from src.utility.reader import Reader

class Day08:
    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def day(_):
        return 8

    # 17024 <- low
    def puzzle1(self):
        playground, max_pairs = self.__data()
        return playground.rough_size(max_pairs)

    def puzzle2(self):
        playground, _ = self.__data()
        return playground.cable_length()


    # -----------------------------------------------------
    # Private Methods
    # -----------------------------------------------------

    def __data(self):
        lines     = Reader().to_lines("src/day08/data/input.txt")
        max_pairs = int(lines[0])
        boxes     = []
        for line in lines[1:]:
            dims = list(map(int, line.split(",")))
            box  = (dims[0], dims[1], dims[2])
            boxes.append(box)
        boxes.sort()
        return Playground(boxes), max_pairs