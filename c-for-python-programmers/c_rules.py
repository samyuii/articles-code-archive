import ctypes

# A C int: 4 bytes, and no check that the number fits
big = ctypes.c_int(2**31)
print(ctypes.sizeof(big), big.value)

# A C string: the letters, then one zero byte
day = ctypes.create_string_buffer(b"Tuesday")
print(len(day), day.raw)

# C's own strlen stops at the first zero byte
libc = ctypes.CDLL(None)
print(libc.strlen(b"Tue\x00sday"))
