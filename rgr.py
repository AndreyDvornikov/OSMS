import numpy as np


def crc(primary: np.ndarray, g: np.ndarray) -> np.ndarray:
    rem = primary.copy()
    g_len = len(g)
    for i in range(len(rem) - g_len + 1):
        if rem[i]:
            rem[i : i + g_len] ^= g
    return rem


msg = "Andrey Dvornikov"
msg8 = np.frombuffer(msg.encode("ascii"), dtype=np.uint8)
bits = np.unpackbits(msg8)

g = np.ones(7, dtype=np.uint8)
bits_g = np.pad(bits, (0, len(g) - 1))

M = crc(bits_g, g)[-6:]

bits_crc = np.concatenate((bits, M))

check = crc(bits_crc, g)[-6:]
print(check)
print(not np.any(check))
