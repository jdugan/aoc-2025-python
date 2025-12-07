class Manifold:
    # -----------------------------------------------------
    # Configuration
    # -----------------------------------------------------

    def __init__(self, points):
        self.points = points


    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def analyze_normal_traversal(self, beam):
        count = 0
        beams = [beam]
        while len(beams) > 0:
            next_ids = [b.south_id() for b in beams]
            beam_ids = set()
            for id in next_ids:
                ids = self._modified_ids(id)
                for id in ids:
                    beam_ids.add(id)
                if len(ids) > 1:
                    count += 1
            beams = [self.points[id] for id in beam_ids]
        return count

    def analyze_quantum_traversal(self, beam):
        loops  = 0
        beams  = [beam]
        counts = {beam.id: 1}
        while len(beams) > 0:
            new_beams  = []
            new_counts = {}
            for beam in beams:
                prev_count = counts[beam.id]
                ids = self._modified_ids(beam.south_id())
                if len(ids) > 0:
                    for id in ids:
                        if id not in new_counts:
                            new_beams.append(self.points[id])
                            new_counts[id] = 0
                        new_counts[id] += prev_count
                else:
                    new_counts[beam.id] = prev_count
            beams  = new_beams
            counts = new_counts
            loops += 1
        return sum(counts.values())


    # -----------------------------------------------------
    # Private Methods
    # -----------------------------------------------------

    def _modified_ids(self, id):
        ids = []
        if id in self.points:
            p = self.points[id]
            if p.value == "^":
                ids.append(p.west_id())
                ids.append(p.east_id())
            else:
                ids.append(id)
        return ids