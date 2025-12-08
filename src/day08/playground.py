from itertools import combinations
from math import prod

from src.day08.circuit import Circuit

class Playground:
    # -----------------------------------------------------
    # Configuration
    # -----------------------------------------------------
    def __init__(self, boxes):
        self.boxes = boxes


    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def cable_length(self):
        max_len  = len(self.boxes)
        circuits = []
        for pair in self._sorted_pairs():
            circuits = self._add_pair_to_circuits(circuits, pair)
            box_len  = sum([len(circuit.boxes) for circuit in circuits])
            if box_len >= max_len:
                circuits = self._compress_circuits(circuits)
            if len(circuits) == 1 and len(circuits[0].boxes) == max_len:
                break
        b0, b1 = pair
        return b0[0] * b1[0]


    def rough_size(self, max_pairs):
        circuits = []
        for pair in self._sorted_pairs()[:max_pairs]:
            circuits = self._add_pair_to_circuits(circuits, pair)
        circuits = self._compress_circuits(circuits)
        lens     = [len(circuit.boxes) for circuit in circuits[:3]]
        return prod(lens)


    # -----------------------------------------------------
    # Private Methods
    # -----------------------------------------------------

    def _add_pair_to_circuits(self, circuits, pair, compress=True):
        found  = False
        b0, b1 = pair
        for circuit in circuits:
            if circuit.has_box(b0) or circuit.has_box(b1):
                circuit.add_box(b0)
                circuit.add_box(b1)
                found = True
                break
        if not found:
            circuits.append(Circuit([b0, b1]))
        return circuits

    def _compress_circuits(self, circuits):
        prev = len(circuits) + 1
        while len(circuits) < prev:
            prev = len(circuits)
            new_circuits = [circuits[0]]
            for c0 in circuits[1:]:
                found = False
                for c1 in new_circuits:
                    if c0.has_connection(c1):
                        for box in c0.boxes:
                            c1.add_box(box)
                        found = True
                        break
                if not found:
                    new_circuits.append(c0)
            circuits = new_circuits
            circuits.sort(key=lambda c: len(c.boxes), reverse=True)
        return circuits

    def _euclidean_distance(self, b0, b1):
        dx = (b0[0] - b1[0]) ** 2
        dy = (b0[1] - b1[1]) ** 2
        dz = (b0[2] - b1[2]) ** 2
        return (dx + dy + dz) ** 0.5

    def _sorted_pairs(self):
        pairs = []
        for b0, b1 in combinations(self.boxes, 2):
            d = self._euclidean_distance(b0, b1)
            pairs.append((d, (b0, b1)))
        pairs.sort(key=lambda x: x[0])
        return [(b0, b1) for _, (b0, b1) in pairs]