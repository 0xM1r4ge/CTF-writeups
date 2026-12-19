#!/usr/bin/env python3
"""Recover the OVERPASS flag from the macro-enabled workbook."""

import base64
import hashlib
import random
import struct
import sys
import zipfile
import zlib
from xml.etree import ElementTree as ET

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}

PASSWORD = b"vmk:feistel:2025-08-17"
SALT_MATERIAL = b"obf-salt\x00\xff"
PBKDF2_ROUNDS = 200_000
FEISTEL_ROUNDS = 8


def shared_strings(xlsm_path):
    with zipfile.ZipFile(xlsm_path) as archive:
        root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
    values = []
    for item in root.findall("m:si", NS):
        values.append("".join(node.text or "" for node in item.findall(".//m:t", NS)))
    return values


def ciphertext_from_workbook(xlsm_path):
    for value in shared_strings(xlsm_path):
        if "." in value and len(value.rsplit(".", 1)[-1]) == 16:
            return value
    raise SystemExit("ciphertext cell was not found")


def derive_key():
    salt = hashlib.sha256(SALT_MATERIAL).digest()
    key = hashlib.pbkdf2_hmac("sha256", PASSWORD, salt, PBKDF2_ROUNDS, dklen=32)
    return salt, key


def xorshift_star(seed):
    state = seed & 0xFFFFFFFFFFFFFFFF
    while True:
        state ^= (state >> 12) & 0xFFFFFFFFFFFFFFFF
        state ^= (state << 25) & 0xFFFFFFFFFFFFFFFF
        state ^= (state >> 27) & 0xFFFFFFFFFFFFFFFF
        yield (state * 2685821657736338717) & 0xFFFFFFFFFFFFFFFF


def keystream(key, length):
    seed = struct.unpack("<Q", hashlib.blake2b(key, digest_size=16).digest()[:8])[0]
    generator = xorshift_star(seed)
    return bytes((next(generator) >> (i % 56)) & 0xFF for i in range(length))


def sbox(key):
    box = list(range(256))
    seed = int.from_bytes(hashlib.sha256(key).digest()[:8], "little")
    random.Random(seed).shuffle(box)
    return box


def round_function(box, block, round_key):
    out = bytearray()
    for index, byte in enumerate(block):
        mixed = box[(byte + round_key + index) & 0xFF]
        out.append(mixed ^ ((round_key * 13 + index * 7) & 0xFF))
    return bytes(out)


def half_lengths(original_length):
    left = original_length // 2
    right = original_length - left
    history = [(left, right)]
    for _ in range(FEISTEL_ROUNDS):
        # L, R = R, (L xor F(R[:len(L)])) + R[len(L):]
        left, right = right, left + max(0, right - left)
        history.append((left, right))
    return history


def invert_feistel(block, original_length, box, round_keys):
    history = half_lengths(original_length)
    left_len, right_len = history[-1]
    if left_len + right_len != len(block):
        return None

    left = block[:left_len]
    right = block[left_len:]
    for round_index in range(FEISTEL_ROUNDS - 1, -1, -1):
        prev_left_len, prev_right_len = history[round_index]
        previous_right = left
        new_right = right[:prev_left_len]
        tail = right[prev_left_len:]
        if len(previous_right) != prev_right_len or len(tail) != max(0, prev_right_len - prev_left_len):
            return None
        stream = round_function(box, previous_right[:prev_left_len], round_keys[round_index])
        previous_left = bytes(a ^ b for a, b in zip(new_right, stream))
        left, right = previous_left, previous_right
    recovered = left + right
    return recovered if len(recovered) == original_length else None


def decrypt(blob):
    reversed_b85, checksum = blob.rsplit(".", 1)
    x4 = base64.a85decode(reversed_b85[::-1], adobe=False)
    if hashlib.sha256(x4).hexdigest()[:16] != checksum:
        raise SystemExit("checksum mismatch")

    salt, key = derive_key()
    permutation = list(range(len(x4)))
    perm_seed = int.from_bytes(hashlib.blake2s(key + salt).digest()[:8], "big")
    random.Random(perm_seed).shuffle(permutation)

    x3 = bytearray(len(x4))
    for index, source in enumerate(permutation):
        x3[source] = x4[index]
    x3 = bytes(x3)

    box = sbox(key)
    round_keys = hashlib.sha256(salt + key).digest()

    for original_length in range(1, len(x3) + 1):
        x2 = invert_feistel(x3, original_length, box, round_keys)
        if x2 is None:
            continue
        compressed = bytes(a ^ b for a, b in zip(x2, keystream(key, len(x2))))
        try:
            return zlib.decompress(compressed)
        except zlib.error:
            continue
    raise SystemExit("decryption failed")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "challenge_6dff.xlsm"
    flag = decrypt(ciphertext_from_workbook(path))
    print(flag.decode())


if __name__ == "__main__":
    main()
