import math

class Equation:
    # -----------------------------------------------------
    # Configuration
    # -----------------------------------------------------

    def __init__(self, operator, terms):
        self.operator = operator
        self.terms    = terms


    # -----------------------------------------------------
    # Public Methods
    # -----------------------------------------------------

    def add_term(self, term):
        self.terms.append(term)

    def calculate(self):
        if self.operator == "+":
            return sum(self.terms)
        else:
            return math.prod(self.terms)