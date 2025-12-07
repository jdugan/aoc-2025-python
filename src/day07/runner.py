from src.day07.manifold import Manifold
from src.day07.point import Point
from src.utility.reader import Reader

class Day07:
    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def day(_):
        return 7

    def puzzle1(self):
        manifold, beam = self._data()
        return manifold.analyze_normal_traversal(beam)

    def puzzle2(self):
        manifold, beam = self._data()
        return manifold.analyze_quantum_traversal(beam)


    # -----------------------------------------------------
    # Private Methods
    # -----------------------------------------------------

    def _data(self):
        points = {}
        lines  = Reader().to_lines("src/day07/data/input.txt")
        for y, row in enumerate(lines):
            for x, col in enumerate(row):
                points[(y, x)] = Point(x, y, col)
        for p in points.values():
            if p.value == "S":
                beam = p
        return Manifold(points), beam
