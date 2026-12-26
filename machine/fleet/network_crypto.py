"""End-to-end encryption between Machines on The Machine Network (docs/network.md).

Each Machine keeps its private keys on disk and publishes X25519, ML-KEM-768 and Ed25519 public keys.
A message to a teammate or friend is sealed for their Machine:

- a fresh X25519 key per message; with the receiver's public key it gives a shared secret (forward secret for the
  sender's side);
- v2 also encapsulates to the receiver's ML-KEM-768 key. HKDF-SHA256 combines both shared secrets, binding both
  encapsulations and both recipient public keys, and derives an encryption key and a MAC key;
- the body is encrypted with HMAC-SHA256 in counter mode as the keystream, then authenticated with HMAC-SHA256
  (encrypt-then-MAC); both from the standard library's OpenSSL-backed hashlib/hmac;
- the sender signs everything with its Ed25519 key, bound to the context the Network routed it in (who to whom, what
  kind, which request), so the Network can't move a sealed message to another conversation or forge one.

The Network sees who talks to whom and when, and the size: never the content. X25519 and Ed25519 come from the
`cryptography` package when it is installed, else from the RFC 7748 and RFC 8032 reference algorithms below (slower,
same results; the tests check both against the RFC test vectors)."""
from __future__ import annotations

import base64
import functools
import hashlib
import hmac
import json
import os
import secrets
import tempfile
from pathlib import Path

from machine.fleet import ml_kem
from machine import portable

LEGACY_VERSION, VERSION = 1, 2
ALG = 'x25519-hkdf-sha256-hmacctr-ed25519'
ALG_V2 = 'x25519-mlkem768-hkdf-sha256-hmacctr-ed25519'
# A sign-in the control plane sealed for this Machine (machine/fleet/core.py connects_round): the same sealing, without a sender
# signature, since this Machine fetched it from the control plane itself over its own token. Its own domain, so it is
# never taken for a message from another Machine.
ALG_BOX = 'x25519-hkdf-sha256-hmacctr-box'
ALG_BOX_V2 = 'x25519-mlkem768-hkdf-sha256-hmacctr-box'
BOX_INFO = b'tm-device-connect/1'
MAX_BODY = 64 * 1024

try:  # fast path
    from cryptography.hazmat.primitives.asymmetric import ed25519 as _ced, x25519 as _cx
    from cryptography.hazmat.primitives import serialization as _cser
    from cryptography.exceptions import InvalidSignature as _CInvalid
except ImportError:  # pragma: no cover - depends on the host
    _ced = _cx = _cser = None


class SealError(ValueError):
    """A sealed message that can't be opened: wrong key, changed on the way, or not from who it says."""


def b64(data):
    return base64.b64encode(data).decode()


def unb64(text, size=None):
    if not isinstance(text, str) or (size is not None and len(text) != 4 * ((size + 2) // 3)):
        raise SealError('bad encoding or size')
    try:
        data = base64.b64decode(text, validate=True)
    except (ValueError, TypeError):
        raise SealError('bad encoding') from None
    if size is not None and len(data) != size:
        raise SealError('bad size')
    return data


# ---------------------------------------------------------------- X25519 (RFC 7748)
P = 2 ** 255 - 19
A24 = 121665


def _x25519_py(k, u):
    k = bytearray(k)
    k[0] &= 248
    k[31] &= 127
    k[31] |= 64
    scalar = int.from_bytes(k, 'little')
    x1 = int.from_bytes(u, 'little') & ((1 << 255) - 1)
    x2, z2, x3, z3, swap = 1, 0, x1, 1, 0
    for t in reversed(range(255)):
        bit = (scalar >> t) & 1
        swap ^= bit
        if swap:
            x2, x3, z2, z3 = x3, x2, z3, z2
        swap = bit
        # sums and differences go into a product unreduced: the product's own reduction covers them
        a, b = x2 + z2, x2 - z2
        aa, bb = a * a % P, b * b % P
        e = aa - bb
        c, d = x3 + z3, x3 - z3
        da, cb = d * a % P, c * b % P
        x3 = (da + cb) ** 2 % P
        z3 = x1 * (da - cb) ** 2 % P
        x2 = aa * bb % P
        z2 = e * (aa + A24 * e) % P
    if swap:
        x2, z2 = x3, z3
    return (x2 * pow(z2, P - 2, P) % P).to_bytes(32, 'little')


def x25519(private, public):
    if _cx:
        try:
            return _cx.X25519PrivateKey.from_private_bytes(private).exchange(_cx.X25519PublicKey.from_public_bytes(public))
        except ValueError:
            raise SealError('bad key') from None
    out = _x25519_py(private, public)
    if out == bytes(32):
        raise SealError('bad key')
    return out


def x25519_public(private):
    if _cx:
        return _cx.X25519PrivateKey.from_private_bytes(private).public_key().public_bytes(_cser.Encoding.Raw, _cser.PublicFormat.Raw)
    # The X25519 base point (u = 9) is the Ed25519 base point under the birational map u = (1 + y) / (1 - y), so the
    # fixed-base table below gives the same public key as the ladder in a fraction of the time
    k = bytearray(private)
    k[0] &= 248
    k[31] &= 127
    k[31] |= 64
    point = _mul_base(int.from_bytes(k, 'little'))
    return ((point[2] + point[1]) * pow(point[2] - point[1], P - 2, P) % P).to_bytes(32, 'little')


# ---------------------------------------------------------------- Ed25519 (RFC 8032, section 6)
Q = P
L = 2 ** 252 + 27742317777372353535851937790883648493
D = -121665 * pow(121666, Q - 2, Q) % Q
I = pow(2, (Q - 1) // 4, Q)


def _sha512(data):
    return hashlib.sha512(data).digest()


def _add(p, q):
    a = (p[1] - p[0]) * (q[1] - q[0]) % Q
    b = (p[1] + p[0]) * (q[1] + q[0]) % Q
    c = 2 * p[3] * q[3] * D % Q
    d = 2 * p[2] * q[2] % Q
    e, f, g, h = b - a, d - c, d + c, b + a
    return (e * f % Q, g * h % Q, f * g % Q, e * h % Q)


def _double(p):
    """2p (RFC 8032, section 5.1.4): cheaper than _add(p, p), the same point."""
    a, b = p[0] * p[0] % Q, p[1] * p[1] % Q
    c = 2 * p[2] * p[2] % Q
    h = a + b
    e = h - (p[0] + p[1]) ** 2
    g = a - b
    f = c + g
    return (e * f % Q, g * h % Q, f * g % Q, e * h % Q)


_ZERO = (0, 1, 1, 0)


def _mul(s, p):
    """s * p by doubling and adding (for a small s: the small-order check). Larger multiples use a _table."""
    out = _ZERO
    while s > 0:
        if s & 1:
            out = _add(out, p)
        p = _double(p)
        s >>= 1
    return out


def _table(point):
    """j * 16^i * point for every four bits i of a 256-bit scalar and j up to 15: about a thousand point additions
    once, then a multiple of that point is at most 64 additions and no doubling."""
    rows, row_base = [], point
    for _ in range(64):
        row = [_ZERO, row_base]
        for _ in range(14):
            row.append(_add(row[-1], row_base))
        rows.append(row)
        row_base = _add(row[15], row_base)  # 16 * this row's base
    return rows


def _mul_table(rows, s):
    """s * the point of `rows` (a _table), for 0 <= s < 2^256."""
    out = _ZERO
    for row in rows:
        if nibble := s & 15:
            out = _add(out, row[nibble])
        s >>= 4
    return out


@functools.cache
def _base_table():
    return _table(G)


def _mul_base(s):
    """s * G: every signature and public key, half of a check."""
    return _mul_table(_base_table(), s)


def _equal(p, q):
    return (p[0] * q[2] - q[0] * p[2]) % Q == 0 and (p[1] * q[2] - q[1] * p[2]) % Q == 0


def _recover_x(y, sign):
    if y >= Q:
        return None
    x2 = (y * y - 1) * pow(D * y * y + 1, Q - 2, Q)
    if x2 == 0:
        return None if sign else 0
    x = pow(x2, (Q + 3) // 8, Q)
    if (x * x - x2) % Q != 0:
        x = x * I % Q
    if (x * x - x2) % Q != 0:
        return None
    if (x & 1) != sign:
        x = Q - x
    return x


_GY = 4 * pow(5, Q - 2, Q) % Q
_GX = _recover_x(_GY, 0)
G = (_GX, _GY, 1, _GX * _GY % Q)


def _compress(p):
    zinv = pow(p[2], Q - 2, Q)
    x, y = p[0] * zinv % Q, p[1] * zinv % Q
    return int.to_bytes(y | ((x & 1) << 255), 32, 'little')


def _decompress(s):
    if len(s) != 32:
        return None
    y = int.from_bytes(s, 'little')
    sign = y >> 255
    y &= (1 << 255) - 1
    x = _recover_x(y, sign)
    return None if x is None else (x, y, 1, x * y % Q)


def _secret_expand(secret):
    h = _sha512(secret)
    a = int.from_bytes(h[:32], 'little')
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, h[32:]


def ed25519_public(secret):
    if _ced:
        return _ced.Ed25519PrivateKey.from_private_bytes(secret).public_key().public_bytes(_cser.Encoding.Raw, _cser.PublicFormat.Raw)
    a, _ = _secret_expand(secret)
    return _compress(_mul_base(a))


def ed25519_sign(secret, message):
    if _ced:
        return _ced.Ed25519PrivateKey.from_private_bytes(secret).sign(message)
    a, prefix = _secret_expand(secret)
    public = _compress(_mul_base(a))
    r = int.from_bytes(_sha512(prefix + message), 'little') % L
    rs = _compress(_mul_base(r))
    h = int.from_bytes(_sha512(rs + public + message), 'little') % L
    return rs + int.to_bytes((r + h * a) % L, 32, 'little')


@functools.lru_cache(maxsize=256)
def _key_point(public):
    """A signing key as a point, or None when it isn't one or has small order: small-order keys cannot establish a
    sender identity, even if a library accepts them."""
    point = _decompress(public)
    if point is None or _equal(_mul(8, point), _ZERO):
        return None
    return point


@functools.lru_cache(maxsize=32)
def _key_table(public):
    """A teammate's or friend's key signs many messages: its own table makes each check a few times faster."""
    return _table(_key_point(public))


def ed25519_verify(public, message, signature):
    if len(public) != 32 or len(signature) != 64:
        return False
    if _key_point(bytes(public)) is None:
        return False
    if _ced:
        try:
            _ced.Ed25519PublicKey.from_public_bytes(public).verify(signature, message)
            return True
        except (_CInvalid, ValueError):
            return False
    rp = _decompress(signature[:32])
    if not rp:
        return False
    s = int.from_bytes(signature[32:], 'little')
    if s >= L:
        return False
    h = int.from_bytes(_sha512(signature[:32] + public + message), 'little') % L
    return _equal(_mul_base(s), _add(rp, _mul_table(_key_table(bytes(public)), h)))


# ---------------------------------------------------------------- keys
def new_keys():
    """This Machine's keypairs, to keep private (mode 600) on the Machine."""
    box, sign = secrets.token_bytes(32), secrets.token_bytes(32)
    # The file version stays at 1 so an older Machine can still read its original keys on rollback.
    return _add_kem({'v': LEGACY_VERSION, 'box': b64(box), 'sign': b64(sign)})


def _add_kem(private):
    return {**private, 'kem': b64(ml_kem.keygen()[1])}


def public_keys(private):
    """Legacy box signature plus a v2 signature binding all three keys, when available."""
    return dict(_public_keys(private['box'], private['sign'], private.get('kem')))


@functools.lru_cache(maxsize=64)
def _public_keys(box, sign, kem):
    """Ed25519 signatures are deterministic: the same private keys always give the same entry, so make it once."""
    box_pub = x25519_public(unb64(box, 32))
    sign_secret = unb64(sign, 32)
    sign_pub = ed25519_public(sign_secret)
    result = {'v': LEGACY_VERSION, 'box': b64(box_pub), 'sign': b64(sign_pub),
              'sig': b64(ed25519_sign(sign_secret, b'tm-network-keys/1\n' + box_pub))}
    if kem is not None:
        kem_pub = _kem_public(kem)
        result.update(v=VERSION, kem=b64(kem_pub),
                      kem_sig=b64(ed25519_sign(sign_secret, _hybrid_advertisement(box_pub, sign_pub, kem_pub))))
    return tuple(result.items())


def _kem_public(encoded):
    try:
        return ml_kem.public_from_private(unb64(encoded, ml_kem.PRIVATE_SIZE))
    except ValueError as error:
        raise SealError('invalid ML-KEM private key') from error


def _hybrid_advertisement(box, sign, kem):
    return b'tm-network-keys/2\n' + box + sign + kem


def check_keys(public):
    """Verify both advertisements. An incomplete or invalid v2 entry is never treated as v1."""
    if not isinstance(public, dict):
        return None
    try:
        box, sign, sig = unb64(public.get('box'), 32), unb64(public.get('sign'), 32), unb64(public.get('sig'), 64)
        version = public.get('v', LEGACY_VERSION)
        if version == VERSION:
            kem = unb64(public.get('kem'), ml_kem.PUBLIC_SIZE)
            kem_sig = unb64(public.get('kem_sig'), 64)
            if not _kem_signed(box, sign, kem, kem_sig):
                return None
        elif version == LEGACY_VERSION and 'kem' not in public and 'kem_sig' not in public:
            kem = None
        else:
            return None
    except SealError:
        return None
    if not _keys_signed(box, sign, sig):
        return None
    return {'box': box, 'sign': sign, 'kem': kem, 'fingerprint': fingerprint(sign, box)}


@functools.lru_cache(maxsize=256)
def _kem_signed(box, sign, kem, sig):
    return ed25519_verify(sign, _hybrid_advertisement(box, sign, kem), sig) and ml_kem.valid_public(kem)


@functools.lru_cache(maxsize=4096)
def _keys_signed(box, sign, sig):
    """The same directory entry is checked on every directory read and every sealed message: verify each entry once
    (without the `cryptography` package a check takes milliseconds, and a Fleet sync made thousands of them)."""
    return ed25519_verify(sign, b'tm-network-keys/1\n' + box, sig)


def fingerprint(sign, box):
    """A Machine's stable safety number. Its signing key authenticates the added ML-KEM key."""
    digest = hashlib.sha256(b'tm-network-fp/1' + sign + box).hexdigest()[:24]
    return ' '.join(digest[i:i + 4] for i in range(0, 24, 4))


def load_or_make(path):
    """Create or upgrade the private file atomically, keeping the existing X25519 and Ed25519 identity."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    def read():
        try:
            found = json.loads(path.read_text())
            if not isinstance(found, dict) or found.get('v') != LEGACY_VERSION:
                raise SealError('invalid key file; do not rotate it automatically')
            unb64(found.get('box'), 32)
            unb64(found.get('sign'), 32)
            if 'kem' in found:
                _kem_public(found['kem'])
            return found
        except FileNotFoundError:
            return None
        except (json.JSONDecodeError, UnicodeError):
            raise SealError('invalid key file; do not rotate it automatically') from None
    found = read()
    if found and 'kem' in found:
        return found
    with path.with_name(path.name + '.lock').open('ab') as lock:
        portable.lock(lock)
        found = read()
        if found and 'kem' in found:
            return found
        if not found:
            try:
                _write_keys(path, new_keys(), replace=False)
                return read()
            except FileExistsError:  # an old process can still publish v1 without taking the lock
                found = read()
        upgraded = _add_kem(found)
        _write_keys(path, upgraded, replace=True)
        return upgraded


def _write_keys(path, keys, *, replace):
    fd, temporary = tempfile.mkstemp(prefix=path.name + '.', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as handle:
            json.dump(keys, handle)
            handle.flush()
            os.fsync(handle.fileno())
        (os.replace if replace else os.link)(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


# ---------------------------------------------------------------- sealing
def _hkdf(secret, salt, info, length=64):
    prk = hmac.new(salt, secret, hashlib.sha256).digest()
    out, block, counter = b'', b'', 1
    while len(out) < length:
        block = hmac.new(prk, block + info + bytes([counter]), hashlib.sha256).digest()
        out += block
        counter += 1
    return out[:length]


def _stream(key, nonce, data):
    out = bytearray()
    for i in range(0, len(data), 32):
        pad = hmac.new(key, nonce + i.to_bytes(8, 'big'), hashlib.sha256).digest()
        out += bytes(a ^ b for a, b in zip(data[i:i + 32], pad))
    return bytes(out)


def context_bytes(context):
    """The routing a sealed message is bound to: purpose (ask/answer), kind, from and to member, and ref (the sender's
    request id for a question, the question's id for an answer). Bytes are the binding as it stands."""
    if isinstance(context, bytes):
        return context
    keep = {k: str(context.get(k) or '') for k in ('p', 'k', 'f', 't', 'r')}
    return json.dumps(keep, sort_keys=True, separators=(',', ':')).encode()


def _combined(x_secret, kem_secret, eph, kem_ct, box, kem, info, ctx):
    # Concatenate-then-HKDF with a fixed-width transcript; no key can be silently omitted.
    prefix = b'tm-network-hybrid/2\x00'
    salt = hashlib.sha256(prefix + eph + kem_ct + box + kem).digest()
    return _hkdf(x_secret + kem_secret, salt, prefix + info + b'\x00' + ctx)


def _seal_payload(body, box, kem, ctx, info, legacy_alg, hybrid_alg):
    data = json.dumps(body, separators=(',', ':'), sort_keys=True).encode()
    if len(data) > MAX_BODY:
        raise SealError('too big')
    eph = secrets.token_bytes(32)
    eph_pub = x25519_public(eph)
    shared = x25519(eph, box)
    if kem is None:
        keys = _hkdf(shared, eph_pub + box, info + ctx)
        env = {'v': LEGACY_VERSION, 'alg': legacy_alg}
    else:
        try:
            kem_ct, kem_secret = ml_kem.encaps(kem)
        except ValueError as error:
            raise SealError('bad ML-KEM public key') from error
        keys = _combined(shared, kem_secret, eph_pub, kem_ct, box, kem, info, ctx)
        env = {'v': VERSION, 'alg': hybrid_alg, 'kem_ct': b64(kem_ct)}
    nonce = secrets.token_bytes(16)
    ct = _stream(keys[:32], nonce, data)
    mac = hmac.new(keys[32:], nonce + ct, hashlib.sha256).digest()
    return {**env, 'eph': b64(eph_pub), 'n': b64(nonce), 'ct': b64(ct), 'mac': b64(mac)}


def _matches(env, legacy_alg, hybrid_alg):
    return isinstance(env, dict) and 'ct' in env and (
        (env.get('v') == LEGACY_VERSION and env.get('alg') == legacy_alg and 'kem_ct' not in env) or
        (env.get('v') == VERSION and env.get('alg') == hybrid_alg and 'kem_ct' in env))


def _payload(env):
    eph, nonce, mac = (unb64(env.get(k), n) for k, n in (('eph', 32), ('n', 16), ('mac', 32)))
    kem_ct = unb64(env.get('kem_ct'), ml_kem.CIPHERTEXT_SIZE) if env['v'] == VERSION else b''
    ct = env.get('ct')
    if not isinstance(ct, str) or len(ct) > 4 * ((MAX_BODY + 2) // 3):
        raise SealError('bad ciphertext size')
    ct = unb64(ct)
    if len(ct) > MAX_BODY:
        raise SealError('too big')
    return eph, kem_ct, nonce, ct, mac


def _signed(ctx, payload):
    eph, kem_ct, nonce, ct, mac = payload
    domain = b'tm-network-msg/2\n' if kem_ct else b'tm-network-msg/1\n'
    return domain + ctx + b'\n' + eph + kem_ct + nonce + ct + mac


def _open_payload(payload, private, ctx, info):
    eph, kem_ct, nonce, ct, mac = payload
    box = unb64(private['box'], 32)
    mine = x25519_public(box)
    shared = x25519(box, eph)
    if kem_ct:
        try:
            dk = unb64(private.get('kem'), ml_kem.PRIVATE_SIZE)
            kem = ml_kem.public_from_private(dk)
            kem_secret = ml_kem.decaps(dk, kem_ct)
        except ValueError as error:
            raise SealError('bad ML-KEM decapsulation') from error
        keys = _combined(shared, kem_secret, eph, kem_ct, mine, kem, info, ctx)
    else:
        keys = _hkdf(shared, eph + mine, info + ctx)
    if not hmac.compare_digest(hmac.new(keys[32:], nonce + ct, hashlib.sha256).digest(), mac):
        raise SealError('changed on the way, or not for this Machine')
    try:
        return json.loads(_stream(keys[:32], nonce, ct))
    except ValueError:
        raise SealError('not readable') from None


def seal(body, private, to_public, context):
    """`body` (JSON-able) sealed for one Machine: only it can open it, and it can check it came from us."""
    recipient = check_keys(to_public)
    if not recipient:
        raise SealError('their keys do not check out')
    ctx = context_bytes(context)
    env = _seal_payload(body, recipient['box'], recipient['kem'], ctx, b'tm-network/1', ALG, ALG_V2)
    env['to'] = recipient['fingerprint']
    env['sig'] = b64(ed25519_sign(unb64(private['sign'], 32), _signed(ctx, _payload(env))))
    return env


def is_sealed(value):
    return _matches(value, ALG, ALG_V2)


def open_sealed(env, private, from_public, context):
    """The body of a sealed message for us, from `from_public`, routed as `context`; SealError otherwise."""
    if not is_sealed(env):
        raise SealError('not a sealed message')
    payload = _payload(env)
    sender = check_keys(from_public)
    if not sender:
        raise SealError('sender keys do not check out')
    ctx = context_bytes(context)
    if not ed25519_verify(sender['sign'], _signed(ctx, payload), unb64(env.get('sig'), 64)):
        raise SealError('not signed by the sender for this conversation')
    return _open_payload(payload, private, ctx, b'tm-network/1')


# ---------------------------------------------------------------- sealed for this Machine by the control plane
def seal_box(body, to_box, context, info=BOX_INFO, *, to_kem=None):
    """Seal for checked recipient public keys (raw bytes). No sender signature: control-plane boxes only."""
    return _seal_payload(body, to_box, to_kem, context_bytes(context), info, ALG_BOX, ALG_BOX_V2)


def open_box(env, private, context, info=BOX_INFO, *, require_hybrid=False):
    """A sign-in sealed for this Machine and bound to `context` ({'p': 'connect', 't': device id, 'r': connect id});
    SealError otherwise. Only for what this Machine fetched from the control plane itself: it carries no signature."""
    if not _matches(env, ALG_BOX, ALG_BOX_V2):
        raise SealError('not sealed for this Machine')
    if require_hybrid and env['v'] != VERSION:
        raise SealError('hybrid sealing required')
    return _open_payload(_payload(env), private, context_bytes(context), info)
