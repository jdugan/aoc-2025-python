from src.day10.machine import Machine
from src.utility.reader import Reader

class Day10:
    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def day(_):
        return 10

    def puzzle1(self):
        machines = self.__data()
        presses  = [m.fewest_presses_to_light_target() for m in machines]
        return sum(presses)

    def puzzle2(self):
        machines = self.__data()
        presses  = [m.fewest_presses_to_joltage_target() for m in machines[4:5]]
        return sum(presses)


    # -----------------------------------------------------
    # Private Methods
    # -----------------------------------------------------

    def __data(self):
        machines = []
        lines    = Reader().to_lines("src/day10/data/input.txt")
        for line in lines:
            idx1           = line.index("]")
            idx2           = line.index("{")
            light_target   = line[1:idx1].strip().replace(".", "0").replace("#", "1")
            joltage_target = [int(s) for s in line[idx2+1:-1].strip().split(",")]
            button_idxs    = []
            for group in line[idx1+1:idx2].strip().split(" "):
                idxs = [int(n) for n in group[1:-1].split(",")]
                button_idxs.append(idxs)
            machines.append(Machine(light_target, joltage_target, button_idxs))
        return machines