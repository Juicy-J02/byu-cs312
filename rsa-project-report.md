# Project Report - RSA and Primality Tests

## Baseline

### Design Experience

*The ModExp algorithm takes in 2 n-bit integers. The first being a number and the second being the Mod of the number.
ModExp will also take a third argument, y, that is an exponent for x. ModExp will be called recursively until y is 0. This
is done by y continually being floor divided in each iteration. For each iteration, the mod of the squared value of the return statement
will be returned. This will eventually return the answer to what the mod of x to the y is.*


### Theoretical Analysis - Prime Number Generation

#### Time 

~~~ 
def mod_exp(x: int, y: int, N: int) -> int:
    if y == 0:                       # O(1) - value check is constant
        return 1                     # 0(1) - returning is constat
    z = mod_exp(x, y // 2, N)        # 0(log n) - Since y is being divided each time
    if y % 2 == 0:
        return (z**2) % N            # 0(1) - returning is constat
    else:
        return (x * (z**2)) % N      # 0(1) - returning is constat
        

def fermat(N: int, k: int) -> bool:
    """
    Returns True if N is prime
    """
    for i in range(k):               # O(k) - goes as many times as k is
        r = random.randint(1, N - 1) # 0(1) - contant to generate randint
        if mod_exp(r, N-1, N) != 1:  # 0(log n) - as discussed with ModExp
            return False             # 0(1) - returning is constat
    return True                      # 0(1) - returning is constat
~~~

***ModExp** The largest operation is the recursive call. This call will divide y by 2 until y is 0. Because of this, the time
complexity of the function will be **O(log n)***

***Fermat** The function will run k times and each time it runs it will call ModExp. Since this function is log n and it calls
this function k times, the complexity of the function will be **O(k log n)***

#### Space

~~~ 
def mod_exp(x: int, y: int, N: int) -> int:   # O(1) - the values being passed in is constant
    if y == 0:
        return 1
    z = mod_exp(x, y // 2, N)                 # O(log n) - the values will continued to be saved as long as y != 0
    if y % 2 == 0:
        return (z**2) % N
    else:
        return (x * (z**2)) % N
        
        
def fermat(N: int, k: int) -> bool:           # O(1) - the values being passed in is constant
    """
    Returns True if N is prime
    """
    for i in range(k):                        # 0(k) - The values will be saved k times
        r = random.randint(1, N - 1) 
        if mod_exp(r, N-1, N) != 1:           # O(log n) - the values will continued to be saved as long as y != 0
            return False             
    return True                     
~~~

***ModExp** The largest operation is the recursive call. This call will divide y by 2 until y is 0. Because of this, the time
complexity of the function will be **O(log n)***

***Fermat** The function will run k times and each time it runs it will call ModExp. Since this function is log n and it calls
this function k times, the complexity of the function will be **O(k log n)***

### Empirical Data

| N    | time (ms)            |
|------|----------------------|
| 64   | 0.002998828887939453 |
| 128  | 0.005510330200195312 |
| 256  | 0.01999497413635254  |
| 512  | 0.0810701847076416   |
| 1024 | 1.8614780902862549   |
| 2048 | 6.116326808929443    |

### Comparison of Theoretical and Empirical Results

- Theoretical order of growth: **O(n log n)** 
- Measured constant of proportionality for theoretical order: **1e-5**
- Empirical order of growth (if different from theoretical): **O(n^2)**
- Measured constant of proportionality for empirical order: **2.73e-7**

![Prime Number Generation Plot](images/Figure_1.png)

*The theoretical order of growth did not match the empirical order of growth. I theorized it would be O(n log n) but it ended up being O(n^2)*

## Core

### Design Experience

*The Euclid extension and is the key to generating public and private keys in the generate key pairs algorithm. The process is done by 
generating two random n_bit prime numbers. A relative prime to these primes - 1 is then found being e. Finally, d is then generated with
euclid's extension on the e and the primes - 1. The algorithm returns the product of the primes, e, and d to give the user
a private and public key.*

### Theoretical Analysis - Key Pair Generation

#### Time 

~~~
def generate_key_pairs(n_bits) -> tuple[int, int, int]:
    """
    Generate RSA public and private key pairs.
    Randomly creates a p and q (two large n-bit primes)
    Computes N = p*q
    Computes e and d such that e*d = 1 mod (p-1)(q-1)
    Return N, e, and d
    """
    p = generate_large_prime(n_bits)                            # 0(n^2) - as found previously
    q = generate_large_prime(n_bits)                            # 0(n^2) - as found previously

    rel = (p - 1) * (q - 1)                                     # 0(1) - contant function                         

    e = 0                                                       # O(1) - setting value is constant

    for prime in primes:                                        # 0(n) - as large as primes is
        x, y, d = euclid_extension(prime, rel)                  # 0(log n) - euclid extension
        if d == 1:                                              # O(1) - value check is constant
            e = prime                                           # O(1) - setting value is constant
            break
    if e is None:                                               # 0(1) - checking for condition is constant
        raise Exception("No valid e")

    N = p * q                                                   # 0(1) - constant function

    x, y, d = euclid_extension(e, rel)                          # 0(log n) - euclid extension

    d = x % rel                                                 # 0(1) - contant function

    return N, e, d                                              # 0(1) - returning is constat


def euclid_extension(a, b):
    if b == 0:
        return 1, 0, a                                          # 0(1) - returning is constat
    x, y, d = euclid_extension(b, a % b)                        # O(log n) - this looks for the GCD of a, b and recurses until it is found
    return y, x - ((a//b) * y), d                               # 0(1) - returning is constat
~~~

*The largest operation is the generation of large primes. This was found in the baseline project and can be observed as **O(n^2)**.
This will overpower any other runtimes.*

#### Space

~~~
def generate_key_pairs(n_bits) -> tuple[int, int, int]:         # O(1) - the values being passed in is constant
    """
    Generate RSA public and private key pairs.
    Randomly creates a p and q (two large n-bit primes)
    Computes N = p*q
    Computes e and d such that e*d = 1 mod (p-1)(q-1)
    Return N, e, and d
    """
    p = generate_large_prime(n_bits)                            # O(k log n) - as found previously
    q = generate_large_prime(n_bits)                            # O(k log n) - as found previously

    rel = (p - 1) * (q - 1)                           

    e = 0      

    for prime in primes:                                        # 0(primes) - The value will be as large as primes is
        x, y, d = euclid_extension(prime, rel)                  # 0(log n) - euclid extension
        if d == 1:                                           
            e = prime                                        
            break
    if e is None:                                               
        raise Exception("No valid e")

    N = p * q                                              

    x, y, d = euclid_extension(e, rel)                       

    d = x % rel                                              

    return N, e, d                                            


def euclid_extension(a, b):                                     # O(1) - the values being passed in is constant
    if b == 0:
        return 1, 0, a                               
    x, y, d = euclid_extension(b, a % b)                        # O(log n) - this looks for the GCD of a, b and recurses until it is found
    return y, x - ((a//b) * y), d                           

~~~

*The largest operation is the generation of large primes. This will fill up the most space with euclid extension coming close due to its
recursive nature making it **O(n log n)**.*

### Empirical Data

| N    | time (ms)            |
|------|----------------------|
| 64   | 0.02200007438659668  |
| 128  | 0.046007633209228516 |
| 256  | 0.10579347610473633  |
| 512  | 1.4456079006195068   |
| 1024 | 14.030128717422485   |
| 2048 | 91.1696240901947     |

### Comparison of Theoretical and Empirical Results

- Theoretical order of growth: **O(n^2)** 
- Measured constant of proportionality for theoretical order: **1e-5**
- Empirical order of growth (if different from theoretical): **O(n^3)**
- Measured constant of proportionality for empirical order: **1e-8**

![Generate Keypair Generation Plot](images/Figure_2.png)

*The theoretical order of growth did not match the empirical order of growth. I theorized it would be O(n^2) but it ended up being O(n^3)*

## Stretch 1

### Design Experience

*This one was not very design heavy, but I was able to meet with a fellow student to swap public keys and decrypt our messages*

### Theoretical Analysis - Encrypt and Decrypt

#### Time 

*Overall the time for the input of encrypt_decrypt_files seems to be 0(n) where n is the size of the file*

#### Space

*Overall the space for the input of encrypt_decrypt_files seems to be 0(n) where n is the size of the file*

### Empirical Data

#### Encryption

| N    | time (ms) |
|------|-----------|
| 64   | 0.000026  |
| 128  | 0.000027  |
| 256  | 0.000028  |
| 512  | 0.000048  |
| 1024 | 0.000089  |
| 2048 | 0.000165  |

#### Decryption

| N    | time (ms)  |
|------|------------|
| 64   | 0.995646   |
| 128  | 1.541270   |
| 256  | 3.159650   |
| 512  | 9.481542   |
| 1024 | 31.814217  |
| 2048 | 113.758778 |

### Comparison of Theoretical and Empirical Results

#### Encryption

- Theoretical order of growth: **O(n)** 
- Measured constant of proportionality for theoretical order: 1.5e1-7
- Empirical order of growth (if different from theoretical): **O(n)**
- Measured constant of proportionality for empirical order: 1.5e1-7

![Encrypt/Decrypt Plot](images/Figure_3.png)

*My theoretical order of growth did match my empirical order of growth*

#### Decryption

- Theoretical order of growth: **O(n)** 
- Measured constant of proportionality for theoretical order: 1.5e1-7
- Empirical order of growth (if different from theoretical): **O(n^2)**
- Measured constant of proportionality for empirical order: 7e1-5

![Encrypt/Decrypt Plot](images/Figure_3.png)

*The theoretical order of growth did not match the empirical order of growth. I theorized it would be O(n) but it ended up being O(n^2)*

### Encrypting and Decrypting With A Classmate

*I met with Gabriel Pochman to encrypt and decrypt our files.*

## Stretch 2

### Design Experience

*Fill me in*

### Discussion: Probabilistic Natures of Fermat and Miller Rabin 

*Fill me in*

## Project Review

*I was able to do the project review for the baseline, core, and stretch 1 with Ben Gubler. We discussed that we thought the writeup took a lot longer than we initially thought it would.
We also talked about how the book was super helpful for the base, core, and stretch 1 requirements. We both had guessed for most of our time that it would take shorter, but for both of us
it took about one measurement more (i.e. n^2 to n^3). Overall we were both happy with the results we got from doing this project.*

