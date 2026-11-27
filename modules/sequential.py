class DFlipFlop:
    """Positive-edge conceptual D flip-flop model."""
    def __init__(self, initial_q=0):
        if initial_q not in (0, 1):
            raise ValueError("Initial state must be 0 or 1.")
        self.q = initial_q

    def clock_rising_edge(self, d: int):
        if d not in (0, 1):
            raise ValueError("D input must be 0 or 1.")
        self.q = d
        return self.q

class BinaryCounter:
    def __init__(self, bits=3):
        if bits < 1:
            raise ValueError("Counter width must be at least 1.")
        self.bits = bits
        self.count = 0

    def tick(self):
        self.count = (self.count + 1) % (2 ** self.bits)
        return format(self.count, f"0{self.bits}b")
