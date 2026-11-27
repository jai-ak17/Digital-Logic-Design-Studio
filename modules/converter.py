def convert_number(value: str, source_base: int, target_base: int) -> str:
    """Convert a non-negative integer string between bases 2, 8, 10 and 16."""
    if source_base not in (2, 8, 10, 16) or target_base not in (2, 8, 10, 16):
        raise ValueError("Supported bases are 2, 8, 10 and 16.")
    number = int(value.strip(), source_base)
    if number < 0:
        raise ValueError("Only non-negative integers are supported.")
    digits = "0123456789ABCDEF"
    if number == 0:
        return "0"
    result = ""
    while number:
        result = digits[number % target_base] + result
        number //= target_base
    return result

def binary_to_gray(binary: str) -> str:
    binary = binary.strip()
    if not binary or any(bit not in "01" for bit in binary):
        raise ValueError("Enter a valid binary number.")
    n = int(binary, 2)
    return format(n ^ (n >> 1), f"0{len(binary)}b")

def gray_to_binary(gray: str) -> str:
    gray = gray.strip()
    if not gray or any(bit not in "01" for bit in gray):
        raise ValueError("Enter a valid Gray code.")
    result = gray[0]
    for bit in gray[1:]:
        result += str(int(result[-1]) ^ int(bit))
    return result
