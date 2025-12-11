class Network:
    # -----------------------------------------------------
    # Configuration
    # -----------------------------------------------------

    def __init__(self, devices):
        self.devices = devices


    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def count_restricted_paths(self, source, destination, stops_required):
        stops_required.sort()
        paths     = 0
        key       = self._format_key(source, [])
        possibles = { key: 1}
        while len(possibles) > 0:
            new_possibles = {}
            for key, count in possibles.items():
                node, stops_made = self._parse_key(key)
                outputs          = self.devices[node]
                for output in outputs:
                    if output == destination:
                        if stops_made == stops_required:
                            paths += count
                    else:
                        new_stops_made = stops_made.copy()
                        if output in stops_required:
                            new_stops_made.append(output)
                            new_stops_made.sort()
                        new_key = self._format_key(output, new_stops_made)
                        if new_key not in new_possibles:
                            new_possibles[new_key] = 0
                        new_possibles[new_key] += count
            possibles = new_possibles
        return paths


    # -----------------------------------------------------
    # Private Methods
    # -----------------------------------------------------

    def _format_key(self, source, stops_made):
        return f"{source}|{",".join(stops_made)}"

    def _parse_key(self, key):
        parts      = key.split("|")
        source     = parts[0]
        stops_made = parts[1].split(",") if len(parts) > 1 and parts[1] != "" else []
        return source, stops_made