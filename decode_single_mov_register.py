import pathlib
from enum import Enum

byte_length = 0
instructions = []


class IntructionOp(Enum):
    MOV = "mov"


instruction_op = {"100010": IntructionOp.MOV.value}
byte_output = ""

for byte in pathlib.Path("listing_0037_single_register_mov").read_bytes():
    byte_value = byte
    i = 7
    byte_string = ""
    while i >= 0:
        bit = (byte_value >> i) & 1
        byte_string += str(bit)
        i -= 1
        if i == 1:  # instruction op
            if instruction_op.__contains__(byte_string):
                byte_output += instruction_op.get(byte_string)
                print(byte_output)
        if i == 0: # d op
