from src.day11.network import Network
from src.utility.reader import Reader

class Day11:
    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def day(_):
        return 11

    def puzzle1(self):
        network = self.__data()
        count   = network.count_restricted_paths("you", "out", [])
        return count

    def puzzle2(self):
        network = self.__data()
        count   = network.count_restricted_paths("svr", "out", ["dac","fft"])
        return count


    # -----------------------------------------------------
    # Private Methods
    # -----------------------------------------------------

    def __data(self):
        devices = {}
        lines   = Reader().to_lines("src/day11/data/input.txt")
        for line in lines:
            parts = line.split(": ")
            source  = parts[0].strip()
            outputs = parts[1].split(" ")
            devices[source] = outputs
        return Network(devices)
