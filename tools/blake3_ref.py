"""blake3_ref.py: BLAKE3 hash (default 32-byte output, no key, no derive) in pure Python, after the reference
implementation of the BLAKE3 paper (reference_impl.py). Only for checking the row-store line checksums of RustRed's
terminal step (blake3 hex, first 16 digits) without a blake3 module; slow (~1 MB/s) but exact. Self-test: the empty
input must give af1349b9f5f9a1a6a0404dea36dcc9499bcb25c9adc112b7cc9a93cae41f3262."""

MASK = 0xFFFFFFFF
IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
CHUNK_START, CHUNK_END, PARENT, ROOT = 1, 2, 4, 8
BLOCK_LEN, CHUNK_LEN = 64, 1024


def _g(s, a, b, c, d, x, y):
    s[a] = (s[a] + s[b] + x) & MASK
    t = s[d] ^ s[a]
    s[d] = ((t >> 16) | (t << 16)) & MASK
    s[c] = (s[c] + s[d]) & MASK
    t = s[b] ^ s[c]
    s[b] = ((t >> 12) | (t << 20)) & MASK
    s[a] = (s[a] + s[b] + y) & MASK
    t = s[d] ^ s[a]
    s[d] = ((t >> 8) | (t << 24)) & MASK
    s[c] = (s[c] + s[d]) & MASK
    t = s[b] ^ s[c]
    s[b] = ((t >> 7) | (t << 25)) & MASK


def _compress(cv, m, counter, block_len, flags):
    s = [cv[0], cv[1], cv[2], cv[3], cv[4], cv[5], cv[6], cv[7], IV[0], IV[1], IV[2], IV[3],
         counter & MASK, (counter >> 32) & MASK, block_len, flags]
    m = list(m)
    for r in range(7):
        _g(s, 0, 4, 8, 12, m[0], m[1])
        _g(s, 1, 5, 9, 13, m[2], m[3])
        _g(s, 2, 6, 10, 14, m[4], m[5])
        _g(s, 3, 7, 11, 15, m[6], m[7])
        _g(s, 0, 5, 10, 15, m[8], m[9])
        _g(s, 1, 6, 11, 12, m[10], m[11])
        _g(s, 2, 7, 8, 13, m[12], m[13])
        _g(s, 3, 4, 9, 14, m[14], m[15])
        if r < 6:
            m = [m[i] for i in PERM]
    for i in range(8):
        s[i] ^= s[i + 8]
        s[i + 8] ^= cv[i]
    return s


def _words(block):
    block = block + b"\0" * (BLOCK_LEN - len(block))
    return [int.from_bytes(block[i:i + 4], "little") for i in range(0, BLOCK_LEN, 4)]


def _chunk_output(chunk, counter):
    """(input cv, block words, counter, block len, flags) of the last block of a chunk."""
    cv = IV
    blocks = [chunk[i:i + BLOCK_LEN] for i in range(0, len(chunk), BLOCK_LEN)] or [b""]
    for index, block in enumerate(blocks[:-1]):
        flags = CHUNK_START if index == 0 else 0
        cv = _compress(cv, _words(block), counter, BLOCK_LEN, flags)[:8]
    last = blocks[-1]
    flags = CHUNK_END | (CHUNK_START if len(blocks) == 1 else 0)
    return (cv, _words(last), counter, len(last), flags)


def _cv(output):
    cv, words, counter, block_len, flags = output
    return _compress(cv, words, counter, block_len, flags)[:8]


def _parent_output(left, right):
    return (IV, list(left) + list(right), 0, BLOCK_LEN, PARENT)


def blake3_hex(data: bytes) -> str:
    chunks = [data[i:i + CHUNK_LEN] for i in range(0, len(data), CHUNK_LEN)] or [b""]
    stack = []
    for index, chunk in enumerate(chunks[:-1]):
        cv = _cv(_chunk_output(chunk, index))
        total = index + 1
        while total & 1 == 0:
            cv = _cv(_parent_output(stack.pop(), cv))
            total >>= 1
        stack.append(cv)
    output = _chunk_output(chunks[-1], len(chunks) - 1)
    while stack:
        output = _parent_output(stack.pop(), _cv(output))
    cv, words, counter, block_len, flags = output
    root = _compress(cv, words, 0, block_len, flags | ROOT)[:8]
    return b"".join(word.to_bytes(4, "little") for word in root).hex()


if __name__ == "__main__":
    import sys
    assert blake3_hex(b"") == "af1349b9f5f9a1a6a0404dea36dcc9499bcb25c9adc112b7cc9a93cae41f3262", blake3_hex(b"")
    # Official test vector input: bytes i % 251, lengths 1023, 1024, 1025, 2048, 3072, 31744 (first 16 hex digits).
    vectors = {1: "2d3adedff11b61f1", 1023: "10108970eeda3eb9", 1024: "42214739f095a406", 1025: "d00278ae47eb27b3",
               2048: "e776b6028c7cd22a", 3072: "b98cb0ff3623be03", 31744: "62b6960e1a44bcc1"}
    for length, prefix in vectors.items():
        got = blake3_hex(bytes(i % 251 for i in range(length)))[:16]
        print(length, got, "ok" if got == prefix else "MISMATCH (expected %s)" % prefix)
    sys.exit(0)
