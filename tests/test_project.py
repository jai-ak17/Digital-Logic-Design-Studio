import unittest
from modules.converter import convert_number, binary_to_gray, gray_to_binary
from modules.logic_gates import gate_output, truth_table
from modules.combinational import half_adder, full_adder, multiplexer_2to1
from modules.sequential import DFlipFlop, BinaryCounter
from modules.fsm import TrafficLightFSM

class TestDigitalLogicStudio(unittest.TestCase):
    def test_converter(self):
        self.assertEqual(convert_number("110110", 2, 10), "54")
        self.assertEqual(convert_number("255", 10, 16), "FF")
    def test_gray_round_trip(self):
        self.assertEqual(gray_to_binary(binary_to_gray("110110")), "110110")
    def test_gates(self):
        self.assertEqual(gate_output("AND", 1, 1), 1)
        self.assertEqual(gate_output("XOR", 1, 1), 0)
        self.assertEqual(gate_output("NOT", 0), 1)
        self.assertEqual(len(truth_table("OR")), 4)
    def test_adders(self):
        self.assertEqual(half_adder(1, 1), {"sum": 0, "carry": 1})
        self.assertEqual(full_adder(1, 1, 1), {"sum": 1, "carry": 1})
    def test_mux(self):
        self.assertEqual(multiplexer_2to1(0, 1, 1), 1)
    def test_sequential(self):
        ff = DFlipFlop()
        self.assertEqual(ff.clock_rising_edge(1), 1)
        counter = BinaryCounter(2)
        self.assertEqual(counter.tick(), "01")
    def test_fsm(self):
        fsm = TrafficLightFSM()
        self.assertEqual(fsm.state, "NS_GREEN")
        self.assertEqual(fsm.tick(), "NS_YELLOW")
        self.assertEqual(fsm.outputs()["east_west"], "RED")

if __name__ == "__main__":
    unittest.main()
