class TrafficLightFSM:
    """Three-state traffic light model: NS_GREEN -> NS_YELLOW -> EW_GREEN."""
    STATES = ("NS_GREEN", "NS_YELLOW", "EW_GREEN", "EW_YELLOW")

    OUTPUTS = {
        "NS_GREEN":  {"north_south": "GREEN",  "east_west": "RED"},
        "NS_YELLOW": {"north_south": "YELLOW", "east_west": "RED"},
        "EW_GREEN":  {"north_south": "RED",    "east_west": "GREEN"},
        "EW_YELLOW": {"north_south": "RED",    "east_west": "YELLOW"},
    }

    NEXT = {
        "NS_GREEN": "NS_YELLOW",
        "NS_YELLOW": "EW_GREEN",
        "EW_GREEN": "EW_YELLOW",
        "EW_YELLOW": "NS_GREEN",
    }

    def __init__(self):
        self.state = "NS_GREEN"

    def tick(self):
        self.state = self.NEXT[self.state]
        return self.state

    def outputs(self):
        return self.OUTPUTS[self.state]
