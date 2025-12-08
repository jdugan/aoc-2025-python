class Circuit:
    # -----------------------------------------------------
    # Configuration
    # -----------------------------------------------------

    def __init__(self, boxes):
        self.boxes = set(boxes)


    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def add_box(self, box):
        self.boxes.add(box)

    def has_box(self, box):
        return box in self.boxes

    def has_connection(self, circuit):
        for box in self.boxes:
            if circuit.has_box(box):
                return True
        return False