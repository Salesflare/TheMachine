"""FIPS 203 ML-KEM-768. Prefer pqcrypto's native backend when installed.

The standard-library fallback follows Algorithms 8–21 with ordinary polynomial
coefficients (no Montgomery representation). Python arithmetic is not constant-time.
The underlying K-PKE is internal; use only the KEM functions below.
"""
from hashlib import sha3_256, sha3_512, shake_128, shake_256
from hmac import compare_digest
from secrets import token_bytes

try:
    from pqcrypto.kem.ml_kem_768 import decaps as _native_decaps, encaps as _native_encaps, keygen as _native_keygen
except ImportError:
    try:  # pqcrypto 0.x (PQClean)
        from pqcrypto.kem.ml_kem_768 import decrypt as _native_decaps, encrypt as _native_encaps, generate_keypair as _native_keygen
    except ImportError:  # optional
        _native_keygen = _native_encaps = _native_decaps = None

_native = (_native_keygen, _native_encaps, _native_decaps) if _native_keygen else None

N, Q, K = 256, 3329, 3
PUBLIC_SIZE, PRIVATE_SIZE, CIPHERTEXT_SIZE = 1184, 2400, 1088
_POLY12 = 384
_PKE_SECRET = K * _POLY12
_ZETAS = tuple(pow(17, int(f'{i:07b}'[::-1], 2), Q) for i in range(128))
_GAMMAS = tuple((-1 if i % 2 else 1) * _ZETAS[64 + i // 2] for i in range(128))


def _encode(poly, bits):
    value = 0
    for x in reversed(poly):
        value = (value << bits) | x
    return value.to_bytes(N * bits // 8, 'little')


def _decode(data, bits):
    value = int.from_bytes(data, 'little')
    mask = (1 << bits) - 1
    return [(value >> (i * bits)) & mask for i in range(N)]


def _vector12(data):
    return [_decode(data[i:i + _POLY12], 12) for i in range(0, _PKE_SECRET, _POLY12)]


def valid_public(ek):
    """FIPS 203 §7.2: the encoded coefficients must be canonical."""
    return len(ek) == PUBLIC_SIZE and all(x < Q for poly in _vector12(ek) for x in poly)


def public_from_private(dk):
    """An expanded decapsulation key includes the encapsulation key and its hash (§7.3)."""
    if len(dk) != PRIVATE_SIZE:
        raise ValueError('bad ML-KEM decapsulation key size')
    ek = dk[_PKE_SECRET:-64]
    if not compare_digest(sha3_256(ek).digest(), dk[-64:-32]):
        raise ValueError('bad ML-KEM decapsulation key hash')
    return ek


def _ntt(poly):
    out, index = poly.copy(), 1
    for size in (128, 64, 32, 16, 8, 4, 2):
        for start in range(0, N, 2 * size):
            zeta = _ZETAS[index]
            index += 1
            for j in range(start, start + size):
                t = zeta * out[j + size]
                out[j + size] = (out[j] - t) % Q
                out[j] = (out[j] + t) % Q
    return out


def _inverse(poly):
    out, index = poly.copy(), 127
    for size in (2, 4, 8, 16, 32, 64, 128):
        for start in range(0, N, 2 * size):
            zeta = _ZETAS[index]
            index -= 1
            for j in range(start, start + size):
                t = out[j]
                out[j] = (t + out[j + size]) % Q
                out[j + size] = (zeta * (out[j + size] - t)) % Q
    return [(3303 * x) % Q for x in out]  # 128^-1 mod q


def _dot(left, right):
    """Sum of pairwise products in the NTT domain (Algorithms 11–12)."""
    out = [0] * N
    for a, b in zip(left, right):
        for i, gamma in enumerate(_GAMMAS):
            j = 2 * i
            out[j] += a[j] * b[j] + gamma * a[j + 1] * b[j + 1]
            out[j + 1] += a[j] * b[j + 1] + a[j + 1] * b[j]
    return [x % Q for x in out]


def _uniform(rho, x, y):
    """SampleNTT, reading successive SHAKE128 rate blocks. Five blocks allow 280 iterations."""
    stream, out = shake_128(rho + bytes((x, y))), []
    for end in range(168, 841, 168):
        block = stream.digest(end)[end - 168:]
        for j in range(0, 168, 3):
            a, b, c = block[j:j + 3]
            for sample in (a | ((b & 15) << 8), (b >> 4) | (c << 4)):
                if sample < Q:
                    out.append(sample)
                    if len(out) == N:
                        return out
    raise ValueError('ML-KEM SampleNTT limit')


def _noise(seed, nonce):
    # SamplePolyCBD with eta=2 for both noise distributions in ML-KEM-768.
    out = []
    for b in shake_256(seed + bytes([nonce])).digest(128):
        out.extend(((b & 3).bit_count() - ((b >> 2) & 3).bit_count(),
                    ((b >> 4) & 3).bit_count() - (b >> 6).bit_count()))
    return out


def _compress(poly, bits):
    mask = (1 << bits) - 1
    return _encode([(((x << bits) + Q // 2) // Q) & mask for x in poly], bits)


def _decompress(data, bits):
    return [(x * Q + (1 << (bits - 1))) >> bits for x in _decode(data, bits)]


def _keygen(d, z):
    """Deterministic ML-KEM.KeyGen_internal (Algorithms 13 and 16)."""
    expanded = sha3_512(d + bytes([K])).digest()
    rho, sigma = expanded[:32], expanded[32:]
    s = [_ntt(_noise(sigma, i)) for i in range(K)]
    e = [_ntt(_noise(sigma, i + K)) for i in range(K)]
    t = [[(x + y) % Q for x, y in zip(_dot([_uniform(rho, j, i) for j in range(K)], s), e[i])]
         for i in range(K)]
    ek = b''.join(_encode(p, 12) for p in t) + rho
    dk = b''.join(_encode(p, 12) for p in s) + ek + sha3_256(ek).digest() + z
    return ek, dk


def _encrypt(ek, message, coins):
    rho, t = ek[-32:], _vector12(ek)
    r = [_ntt(_noise(coins, i)) for i in range(K)]
    e1 = [_noise(coins, i + K) for i in range(K)]
    e2 = _noise(coins, 2 * K)
    u = [[(x + y) % Q for x, y in zip(_inverse(_dot([_uniform(rho, i, j) for j in range(K)], r)), e1[i])]
         for i in range(K)]
    v = [(x + y + m) % Q for x, y, m in zip(_inverse(_dot(t, r)), e2, _decompress(message, 1))]
    return b''.join(_compress(p, 10) for p in u) + _compress(v, 4)


def _decrypt(dk, ct):
    u = [_ntt(_decompress(ct[i:i + 320], 10)) for i in range(0, 960, 320)]
    v = _decompress(ct[960:], 4)
    return _compress([(x - y) % Q for x, y in zip(v, _inverse(_dot(_vector12(dk), u)))], 1)


def _encaps(ek, m):
    """Deterministic ML-KEM.Encaps_internal (Algorithm 17)."""
    expanded = sha3_512(m + sha3_256(ek).digest()).digest()
    return _encrypt(ek, m, expanded[32:]), expanded[:32]


def _decaps(dk, ct, ek):
    """ML-KEM.Decaps_internal (Algorithm 18), including implicit rejection."""
    m = _decrypt(dk, ct)
    expanded = sha3_512(m + dk[-64:-32]).digest()
    fallback = shake_256(dk[-32:] + ct).digest(32)
    mask = -compare_digest(ct, _encrypt(ek, m, expanded[32:]))
    return bytes(b ^ ((a ^ b) & mask) for a, b in zip(expanded[:32], fallback))


def keygen():
    """Return (encapsulation key, decapsulation key)."""
    return _native[0]() if _native else _keygen(token_bytes(32), token_bytes(32))


def encaps(ek):
    """Return (ciphertext, shared secret)."""
    if not valid_public(ek):
        raise ValueError('bad ML-KEM encapsulation key')
    return _native[1](ek) if _native else _encaps(ek, token_bytes(32))


def decaps(dk, ct):
    """Return a shared secret, including for invalid ciphertexts of the right size."""
    if len(ct) != CIPHERTEXT_SIZE:
        raise ValueError('bad ML-KEM ciphertext size')
    ek = public_from_private(dk)
    return _native[2](dk, ct) if _native else _decaps(dk, ct, ek)
