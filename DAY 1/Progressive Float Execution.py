import struct
numbers=float(input())
numbers=struct.unpack('f',struct.pack('f',numbers))[0]
print(f"{numbers:.5f}")
print(f"{numbers:.4f}")
print(f"{numbers:.3f}")
print(f"{numbers:.2f}")
print(f"{numbers:.1f}")
print(f"{numbers:.0f}")