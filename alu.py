MIN_16BIT = -32768 
MAX_16BIT = 32767
MASK_16BIT=0xFFFF 
SIGN_BIT_16BIT= 0x8000
WRAP_16BIT=0x10000 

def to_16bit(value : int ) ->int :
    """Convert any integar into a signed 16_bit value[-32768 , 32767] with wrap-around."""
    masked = int(value) & MASK_16BIT 
    if masked & SIGN_BIT_16BIT :
        return masked - WRAP_16BIT 
    return masked  

def Add(ac : int , operand: int) -> int :
    """Add operand to AC with 16-bit wrap-around."""
    return to_16bit(to_16bit(ac) + to_16bit(operand)) 

def Subt(ac: int , operand: int) -> int :
    """Subtract operand from AC (AC - operand) with 16 -bit wrap-around."""
    return to_16bit(to_16bit(ac) - to_16bit(operand))

def Mult(ac: int , operand: int ) -> int :
    """Multipy AC by operand (AC * operand) with 16-bit wrap-around."""
    return to_16bit(to_16bit(ac) * to_16bit(operand)) 

def Div(ac: int , operand :int ) -> int :
    """Divide AC by operand (AC / operand) rounding toward zero ; raise on division by zero."""
    a=to_16bit(ac) 
    b=to_16bit(operand) 
    if b == 0 :
        raise ZeroDivisionError("Runtime Error: division by zero in ALU.")
    quotient = int (a / b)
    return to_16bit (quotient) 

def And(ac : int , operand : int ) -> int :
    """Bitwise AND between AC and operand in 16_bit."""
    return to_16bit(to_16bit(ac) & to_16bit(operand))

def Or(ac: int , operand :int) -> int :
    """Bitwise OR between AC and operand in 16-bit."""
    return to_16bit(to_16bit(ac) | to_16bit(operand))

def Not(ac : int) -> int :
    """Bitwise NOT of 16-bit AC(equals -AC  - 1 in two's complement)."""
    return to_16bit(~to_16bit(ac))

def Clear() -> int :
    """Clear AC to 0.""" 
    return 0 
