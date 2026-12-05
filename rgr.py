from random import randint

import numpy as np


def crc(primary: np.ndarray, g: np.ndarray) -> np.ndarray:
    rem = primary.copy()
    g_len = len(g)
    for i in range(len(rem) - g_len + 1):
        if rem[i]:
            rem[i : i + g_len] ^= g
    return rem


def gold_sequence(x_init: list[int], y_init: list[int], length: int = 31) -> np.ndarray:
    x = np.array(x_init, dtype=np.uint8)
    y = np.array(y_init, dtype=np.uint8)
    seq = np.empty(length, dtype=np.uint8)

    for i in range(length):
        seq[i] = x[0] ^ y[0]
        bx = x[2] ^ x[0]
        by = y[2] ^ y[0]
        x = np.roll(x, -1)
        y = np.roll(y, -1)
        x[-1] = bx
        y[-1] = by

    return seq


sigma = 0.2
Nframes = 10

msg = "Andrey Dvornikov"
msg8 = np.frombuffer(msg.encode("ascii"), dtype=np.uint8)
bits = np.unpackbits(msg8)

g = np.ones(7, dtype=np.uint8)
bits_g = np.pad(bits, (0, len(g) - 1))

M = crc(bits_g, g)[-6:]

bits_crc = np.concatenate((bits, M))

check = crc(bits_crc, g)[-6:]

G_seq = gold_sequence([1, 0, 0, 0, 0], [0, 1, 0, 0, 0])
frame = np.concatenate((G_seq, bits_crc))
signal_tx = np.repeat(frame, Nframes).astype(np.float64)
buffer = np.zeros(2 * len(signal_tx), dtype=np.float64)

shift = randint(0, len(signal_tx))
buffer[shift : shift + len(signal_tx)] = signal_tx
noise = np.random.normal(0.0, sigma, size=len(buffer))

buffer_noise = buffer + noise
