def half_adder(a: int, b: int):
    _check(a, b)
    return {"sum": a ^ b, "carry": a & b}

def full_adder(a: int, b: int, cin: int):
    _check(a, b, cin)
    total = a + b + cin
    return {"sum": total % 2, "carry": total // 2}

def _check(*bits):
    if any(bit not in (0, 1) for bit in bits):
        raise ValueError("All inputs must be 0 or 1.")

def multiplexer_2to1(i0: int, i1: int, select: int):
    _check(i0, i1, select)
    return i0 if select == 0 else i1
