def gate_output(gate: str, a: int, b: int = 0) -> int:
    """Evaluate a one- or two-input logic gate."""
    if a not in (0, 1) or b not in (0, 1):
        raise ValueError("Inputs must be 0 or 1.")
    gate = gate.upper()
    operations = {
        "AND": a & b, "OR": a | b, "XOR": a ^ b,
        "NAND": 1 - (a & b), "NOR": 1 - (a | b),
        "XNOR": 1 - (a ^ b), "NOT": 1 - a
    }
    if gate not in operations:
        raise ValueError("Unsupported gate.")
    return operations[gate]

def truth_table(gate: str):
    gate = gate.upper()
    if gate == "NOT":
        return [(a, gate_output(gate, a)) for a in (0, 1)]
    return [(a, b, gate_output(gate, a, b))
            for a in (0, 1) for b in (0, 1)]
