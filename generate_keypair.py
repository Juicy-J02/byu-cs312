import random
import sys
from time import time
from prime_number_generation import generate_large_prime

# When trying to find a relatively prime e for (p-1) * (q-1)
# use this list of 25 primes
# If none of these work, throw an exception (and let the instructors know!)
primes = [
    2,
    3,
    5,
    7,
    11,
    13,
    17,
    19,
    23,
    29,
    31,
    37,
    41,
    43,
    47,
    53,
    59,
    61,
    67,
    71,
    73,
    79,
    83,
    89,
    97,
]


def generate_key_pairs(n_bits) -> tuple[int, int, int]:
    """
    Generate RSA public and private key pairs.
    Randomly creates a p and q (two large n-bit primes)
    Computes N = p*q
    Computes e and d such that e*d = 1 mod (p-1)(q-1)
    Return N, e, and d
    """
    p = generate_large_prime(n_bits)
    q = generate_large_prime(n_bits)

    rel = (p - 1) * (q - 1)

    e = 0

    for prime in primes:
        x, y, d = euclid_extension(prime, rel)
        if d == 1:
            e = prime
            break
    if e is None:
        raise Exception("No valid e")

    N = p * q

    x, y, d = euclid_extension(e, rel)

    d = x % rel

    return N, e, d


def euclid_extension(a, b):
    if b == 0:
        return 1, 0, a
    x, y, d = euclid_extension(b, a % b)
    return y, x - ((a//b) * y), d


def main(n_bits: int, filename_stem: str):
    start = time()
    N, e, d = generate_key_pairs(n_bits)
    print(f'{time() - start} seconds elapsed')

    public_file = filename_stem + '.public.txt'
    with open(public_file, 'w') as file:
        file.writelines([
            str(N),
            '\n',
            str(e)
        ])
    print(public_file, 'written')

    private_file = filename_stem + '.private.txt'
    with open(private_file, 'w') as file:
        file.writelines([
            str(N),
            '\n',
            str(d)
        ])
    print(private_file, 'written')


if __name__ == '__main__':
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    N = np.array([64, 128, 256, 512, 1024, 2048])

    # Encryption times (ms)
    enc_time = np.array([0.000026,
                         0.000027,
                         0.000028,
                         0.000048,
                         0.000089,
                         0.000165])

    # Decryption times (ms)
    dec_time = np.array([0.995646,
                         1.541270,
                         3.159650,
                         9.481542,
                         31.814217,
                         113.758778])

    # --- Encryption fits ---
    c_enc_on = np.mean(enc_time / N)  # O(n)
    theoretical_enc_on = c_enc_on * N


    # --- Decryption fits ---
    c_dec_n3 = np.mean(dec_time[-3:] / (N[-3:] ** 2))  # O(n^3) using last 3 points
    theoretical_dec_n3 = c_dec_n3 * (N ** 2)

    # --- Plot ---
    plt.figure(figsize=(8, 6))
    plt.plot(N, enc_time, 'o-', label="Encryption")
    plt.plot(N, dec_time, 'o-', label="Decryption")
    plt.plot(N, theoretical_enc_on, '--', label="O(n)")
    plt.plot(N, theoretical_dec_n3, '--', label="O(n^2)")

    plt.xlabel("Input Size N")
    plt.ylabel("Time (ms)")
    plt.title("Encryption vs Decryption Times")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.show()

    main(64, "keys.txt")
