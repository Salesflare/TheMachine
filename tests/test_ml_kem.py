"""ML-KEM-768 against NIST ACVP, and interoperability with the optional native backend."""
import json
import unittest
from pathlib import Path
from time import perf_counter
from unittest.mock import patch

from machine.fleet import ml_kem as kem

VECTORS = json.loads((Path(__file__).with_name('fixtures') / 'ml_kem_768_acvp.json').read_text())


class MlKem(unittest.TestCase):
    def test_fallback_nist_keygen(self):
        for row in VECTORS['keygen']:
            with self.subTest(tcId=row['tcId']), patch.object(kem, '_native', None), patch.object(
                    kem, 'token_bytes', side_effect=[bytes.fromhex(row[k]) for k in ('d', 'z')]):
                self.assertEqual(kem.keygen(), tuple(bytes.fromhex(row[k]) for k in ('ek', 'dk')))

    def test_fallback_nist_encaps(self):
        for row in VECTORS['encaps']:
            with self.subTest(tcId=row['tcId']), patch.object(kem, '_native', None), patch.object(
                    kem, 'token_bytes', return_value=bytes.fromhex(row['m'])):
                self.assertEqual(kem.encaps(bytes.fromhex(row['ek'])), tuple(bytes.fromhex(row[k]) for k in ('c', 'k')))

    def test_fallback_nist_decaps_including_implicit_rejection(self):
        for row in VECTORS['decaps']:
            with self.subTest(tcId=row['tcId'], valid=row['testPassed']), patch.object(kem, '_native', None):
                self.assertEqual(kem.decaps(bytes.fromhex(row['dk']), bytes.fromhex(row['c'])), bytes.fromhex(row['k']))

    def test_key_and_ciphertext_checks(self):
        ek, dk = kem.keygen()
        ct, _ = kem.encaps(ek)
        with self.assertRaises(ValueError):
            kem.encaps(b'\xff\xff' + ek[2:])  # noncanonical first 12-bit coefficient
        with self.assertRaises(ValueError):
            kem.decaps(dk, ct[:-1])
        with self.assertRaises(ValueError):
            kem.decaps(dk[:-64] + bytes(64), ct)  # embedded public-key hash

    @unittest.skipUnless(kem._native, 'optional pqcrypto backend not installed')
    def test_native_and_fallback_exchange_both_ways(self):
        fallback_ek, fallback_dk = kem._keygen(bytes(32), bytes(32))
        native_ek, native_dk = kem.keygen()
        ct, secret = kem.encaps(fallback_ek)
        self.assertEqual(kem._decaps(fallback_dk, ct, fallback_ek), secret)
        ct, secret = kem._encaps(native_ek, bytes(32))
        self.assertEqual(kem.decaps(native_dk, ct), secret)
        for row in VECTORS['decaps']:
            self.assertEqual(kem.decaps(bytes.fromhex(row['dk']), bytes.fromhex(row['c'])), bytes.fromhex(row['k']))


def benchmark():
    with patch.object(kem, '_native', None):
        ek, dk = kem.keygen()
        start = perf_counter()
        ct, sent = kem.encaps(ek)
        enc = perf_counter() - start
        start = perf_counter()
        received = kem.decaps(dk, ct)
        dec = perf_counter() - start
    assert sent == received
    print(f'Pure Python ML-KEM-768: encaps {enc * 1000:.2f} ms, decaps {dec * 1000:.2f} ms')


if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['--benchmark']:
        benchmark()
    else:
        unittest.main()
