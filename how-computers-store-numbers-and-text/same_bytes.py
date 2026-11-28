import struct

data = b"Data"                          # four bytes, as Python writes them

print(data.hex(" "))                    # the bytes themselves, in hexadecimal
print(data.decode("ascii"))             # read as text
print(int.from_bytes(data, "big"))      # read as a whole number
print(struct.unpack(">f", data)[0])     # read as a number with a fraction
