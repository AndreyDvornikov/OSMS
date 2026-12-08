import matplotlib.pyplot as plt
import numpy as np


def hamming_enc(source):
    pad = (-len(source)) % 4
    source = np.pad(source, (0, pad))
    d = source.reshape(-1, 4)
    d1, d2, d3, d4 = d.T
    p1 = d1 ^ d2 ^ d4
    p2 = d1 ^ d3 ^ d4
    p3 = d2 ^ d3 ^ d4
    data = np.column_stack([p1, p2, d1, p3, d2, d3, d4])
    return data.reshape(-1)


def hamming_dec(rx, l):
    b = rx.reshape(-1, 7).copy()
    b1, b2, b3, b4, b5, b6, b7 = b.T
    s1 = b1 ^ b3 ^ b5 ^ b7
    s2 = b2 ^ b3 ^ b6 ^ b7
    s3 = b4 ^ b5 ^ b6 ^ b7
    e_pos = s1 + 2 * s2 + 4 * s3
    err = e_pos > 0
    b[err, e_pos[err] - 1] ^= 1
    return b[:, [2, 4, 5, 6]].reshape(-1)[:l]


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


def fcorr(x: np.ndarray, y: np.ndarray):
    buflen = len(x)
    preamlen = len(y)
    res = np.zeros(buflen - preamlen + 1)
    for i in range(len(res)):
        res[i] += np.dot(x[i : i + preamlen], y)
    return res


def decode_bits(rx_buf: np.ndarray, nframes: int, threshold: float = 0.5) -> np.ndarray:
    return (rx_buf.reshape(-1, nframes).mean(axis=1) > threshold).astype(np.uint8)


def zone(
    sig: np.ndarray, label: str, nframes: int = 1, shift: int = 0, step: bool = True
) -> None:
    gold_end = shift + len(G_seq) * nframes
    data_end = gold_end + len(bits) * nframes
    crc_end = shift + len(frame) * nframes

    plt.figure()
    if step:
        plt.stairs(sig, range(len(sig) + 1), label=label)
    else:
        plt.plot(range(len(sig)), sig, label=label)
    plt.axvspan(shift, gold_end, alpha=0.3, color="orange", label="Голд")
    plt.axvspan(gold_end, data_end, alpha=0.3, color="green", label=msg)
    plt.axvspan(data_end, crc_end, alpha=0.1, color="blue", label="CRC")
    plt.title(label)
    plt.xlabel("Биты" if nframes == 1 and shift == 0 else "Отсчёты")
    plt.ylabel("Значение" if nframes == 1 and shift == 0 else "Амплитуда")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()


def spectre(signals, title):
    plt.figure()
    for label, sig in signals:
        freqs = np.fft.rfftfreq(len(sig))
        amp = np.abs(np.fft.rfft(sig)) / len(sig)
        plt.plot(freqs, amp, label=label, alpha=0.8)
    plt.title(title)
    plt.xlabel("Нормированная частота")
    plt.ylabel("Амплитуда")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()


def launcher(shift, buffer, signal_tx, sigma=0.2, hamming=False):
    noise = np.random.normal(0.0, sigma, size=len(buffer))
    buffer_noise = buffer + noise
    # zone(
    #    buffer_noise,
    #    f"Зашумлённый сигнал (sigma={sigma})",
    #    nframes=Nframes,
    #    shift=shift,
    #    step=False,
    # )
    # spectre(
    #    [
    #        ("Передаваемый сигнал", buffer),
    #        (f"Принимаемый сигнал (sigma={sigma})", buffer_noise),
    #    ],
    #    f"Спектры TX и RX сигналов (sigma={sigma})",
    # )

    preambula = np.repeat(G_seq, Nframes).astype(np.float64)

    preambula = 2 * preambula - 1
    corr = fcorr(buffer_noise, preambula)
    shift_est = np.argmax(corr[: len(buffer_noise) - len(signal_tx) + 1])
    print("shift_est =", shift_est)
    rx_buf = buffer_noise[shift_est : shift_est + len(signal_tx)]

    rx_buf = decode_bits(rx_buf, Nframes)
    rx_buf = rx_buf[len(G_seq) :]
    if hamming == True:
        rx_buf = hamming_dec(rx_buf, len(bits_crc))
    rx_data = rx_buf[: len(bits)]
    ber = np.mean(bits ^ rx_data)
    Mrx = crc(rx_buf, g)[-6:]
    print("CRC_rx =", Mrx)
    msg_rx = np.packbits(rx_buf[:-6]).tobytes().decode("ascii", errors="replace")
    print(msg_rx)
    if np.any(Mrx):
        print("Пакет повреждён!")
    else:
        print("Ошибок не обнаружено.")
    bler = int(np.any(Mrx))
    return ber, bler


if __name__ == "__main__":
    msg = input("Введите имя и фамилию латиницей: ").strip() or "Andrey Dvornikov"
    msg8 = np.frombuffer(msg.encode("ascii"), dtype=np.uint8)
    bits = np.unpackbits(msg8)

    # plt.figure()
    # plt.stairs(bits, range(len(bits) + 1), label="Биты данных")
    # plt.title("Битовая последовательность данных")
    # plt.xlabel("Биты")
    # plt.ylabel("Значение")
    # plt.grid(True, alpha=0.3)
    # plt.legend()
    # plt.show()

    g = np.ones(7, dtype=np.uint8)
    bits_g = np.pad(bits, (0, len(g) - 1))

    en_hamming = False
    fig, (ax_ber, ax_bler) = plt.subplots(1, 2, figsize=(12, 5))

    for eh in range(2):
        M = crc(bits_g, g)[-6:]
        bits_crc = np.concatenate((bits, M))
        print("CRC_tx =", M)

        G_seq = gold_sequence([1, 0, 0, 0, 0], [0, 1, 0, 0, 0])
        if en_hamming:
            bits_ham = hamming_enc(bits_crc)
            frame = np.concatenate((G_seq, bits_ham))
        else:
            frame = np.concatenate((G_seq, bits_crc))
        # zone(frame, "Сформированный кадр")

        shift = 30
        while shift not in range(len(frame)):
            print("Введите сдвиг сигнала: ")
            shift = int(input())

        Nfs = [2, 20]
        for Nframes in Nfs:
            signal_tx = np.repeat(frame, Nframes).astype(np.float64)
            # zone(signal_tx, "Сигнал после апсемплинга", nframes=Nframes)

            buffer = np.zeros(2 * len(signal_tx), dtype=np.float64)
            buffer[shift : shift + len(signal_tx)] = signal_tx
            # zone(buffer, "Сигнал со сдвигом в буфере", nframes=Nframes, shift=shift)

            sigma_input = input("Введите sigma (Enter для 0.2, 0.5, 1.0): ").strip()
            sigmas = (float(sigma_input),) if sigma_input else np.arange(0.0, 2.0, 0.1)
            bersigma = []
            blersigma = []
            for sigma in sigmas:
                print(f"sigma={sigma}: ", end="")
                ber = 0.0
                bler = 0.0
                for i in range(100):
                    be, bl = launcher(shift, buffer, signal_tx, sigma, en_hamming)
                    ber += be
                    bler += bl
                bersigma.append(ber / 100)
                blersigma.append(bler / 100)
            label = f"N = {Nframes}, Hamming" if en_hamming else f"N = {Nframes}"
            ax_ber.plot(sigmas, bersigma, label=label)
            ax_bler.plot(sigmas, blersigma, label=label)
        en_hamming = True

    ax_ber.set_title("BER")
    ax_ber.set_xlabel("sigma")
    ax_ber.set_ylabel("BER")
    ax_ber.grid(True)
    ax_ber.legend()

    ax_bler.set_title("BLER")
    ax_bler.set_xlabel("sigma")
    ax_bler.set_ylabel("BLER")
    ax_bler.grid(True)
    ax_bler.legend()

    plt.tight_layout()
    plt.show()

    # sig_short = np.repeat(frame, Nframes // 2).astype(np.float64)
    # sig_mid = signal_tx
    # sig_long = np.repeat(frame, 2 * Nframes).astype(np.float64)
    # spectre(
    #     [
    #         (f"Короткие символы (N={Nframes // 2})", sig_short),
    #         (f"Средние символы (N={Nframes})", sig_mid),
    #         (f"Длинные символы (N={2 * Nframes})", sig_long),
    #     ],
    #     "Спектры сигналов с разной длительностью символа",
    # )
