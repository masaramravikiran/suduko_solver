"""
String Compression & Decompression Tool
Run: python compression_tool.py
Includes:
- Run-Length Encoding (RLE) encode/decode
- Basic LZW compress/decompress
"""

from typing import List

# ---------- RLE (Run-Length Encoding) ----------

def rle_encode(s: str) -> str:
    if not s:
        return ''
    out = []
    prev = s[0]
    count = 1
    for ch in s[1:]:
        if ch == prev:
            count += 1
        else:
            out.append(f"{count}{prev}")
            prev = ch
            count = 1
    out.append(f"{count}{prev}")
    return ''.join(out)


def rle_decode(encoded: str) -> str:
    if not encoded:
        return ''
    out = []
    count_chars = ''
    for ch in encoded:
        if ch.isdigit():
            count_chars += ch
        else:
            if not count_chars:
                raise ValueError("Invalid RLE string")
            count = int(count_chars)
            out.append(ch * count)
            count_chars = ''
    return ''.join(out)


# ---------- LZW (basic) ----------

def lzw_compress(uncompressed: str) -> List[int]:
    dict_size = 256
    dictionary = {chr(i): i for i in range(dict_size)}
    w = ""
    result: List[int] = []
    for c in uncompressed:
        wc = w + c
        if wc in dictionary:
            w = wc
        else:
            result.append(dictionary[w])
            dictionary[wc] = dict_size
            dict_size += 1
            w = c
    if w:
        result.append(dictionary[w])
    return result


def lzw_decompress(compressed: List[int]) -> str:
    dict_size = 256
    dictionary = {i: chr(i) for i in range(dict_size)}
    if not compressed:
        return ''
    w = dictionary[compressed[0]]
    result = [w]
    for k in compressed[1:]:
        if k in dictionary:
            entry = dictionary[k]
        elif k == dict_size:
            entry = w + w[0]
        else:
            raise ValueError('Bad compressed k: %s' % k)
        result.append(entry)
        dictionary[dict_size] = w + entry[0]
        dict_size += 1
        w = entry
    return ''.join(result)


if __name__ == '__main__':
    # RLE Demo
    sample = 'AAAABBBCCDAA'
    print('Original:', sample)
    encoded = rle_encode(sample)
    print('RLE Encoded:', encoded)
    decoded = rle_decode(encoded)
    print('RLE Decoded:', decoded)
    print('RLE OK:', decoded == sample)

    # LZW Demo
    text = 'TOBEORNOTTOBEORTOBEORNOT'
    print('\nOriginal text:', text)
    compressed = lzw_compress(text)
    print('LZW Compressed:', compressed)
    decompressed = lzw_decompress(compressed)
    print('LZW Decompressed:', decompressed)
    print('LZW OK:', decompressed == text)
