import heapq
import struct
from collections import Counter


# ==============================================================================
# LEVEL 1: Binary Run-Length Encoding (RLE)
# ==============================================================================
def level_1_compress(text):
    """
    Compresses a string using binary Run-Length Encoding over its UTF-8 bytes.
    Consecutive identical bytes are emitted as (count, byte) pairs, splitting
    runs longer than 255 bytes.

    Args:
        text (str): The input text to compress.

    Returns:
        bytes: The RLE-compressed byte stream.
    """
    raw = text.encode("utf-8")
    if not raw:
        return b""

    compressed = bytearray()
    current_byte = raw[0]
    run_length = 1

    for byte_val in raw[1:]:
        if byte_val == current_byte and run_length < 255:
            run_length += 1
        else:
            compressed.append(run_length)
            compressed.append(current_byte)
            current_byte = byte_val
            run_length = 1

    compressed.append(run_length)
    compressed.append(current_byte)
    return bytes(compressed)


def level_1_decompress(data):
    """
    Decompresses binary Run-Length Encoded bytes back into a UTF-8 string.

    Args:
        data (bytes): Compressed bytes produced by level_1_compress.

    Returns:
        str: The restored original string.
    """
    if not data:
        return ""

    if len(data) % 2 != 0:
        raise ValueError("Corrupted RLE stream: expected an even number of bytes.")

    out = bytearray()
    for i in range(0, len(data), 2):
        run_length = data[i]
        byte_val = data[i + 1]
        out.extend(bytes((byte_val,)) * run_length)

    return out.decode("utf-8")


# ==============================================================================
# LEVEL 2: Self-Contained Huffman Coding
# ==============================================================================
def _build_huffman_tree(freq_items):
    """
    Builds a deterministic Huffman binary tree from sorted (byte_val, freq) pairs.

    Args:
        freq_items (list[tuple[int, int]]): Sorted (byte_value, frequency) pairs.

    Returns:
        int | tuple: Root node of the Huffman tree (int leaf or (left, right) tuple).
    """
    heap = []
    uid = 0
    for byte_val, freq in freq_items:
        heapq.heappush(heap, (freq, uid, byte_val))
        uid += 1

    while len(heap) > 1:
        freq1, _, left = heapq.heappop(heap)
        freq2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (freq1 + freq2, uid, (left, right)))
        uid += 1

    return heap[0][2]


def _generate_huffman_codes(node, prefix, codes):
    """
    Populates a mapping from byte value to binary bitstring via tree traversal.

    Args:
        node (int | tuple): Current Huffman tree node.
        prefix (str): Accumulated bit prefix ('0' / '1').
        codes (dict[int, str]): Output mapping of byte value -> bitstring.
    """
    if isinstance(node, int):
        codes[node] = prefix or "0"
        return

    _generate_huffman_codes(node[0], prefix + "0", codes)
    _generate_huffman_codes(node[1], prefix + "1", codes)


_BYTE_TO_BITS = tuple(
    tuple((byte_val >> shift) & 1 for shift in range(7, -1, -1))
    for byte_val in range(256)
)


def level_2_compress(text):
    """
    Compresses a string using self-contained static Huffman coding over UTF-8 bytes.
    Packs the original byte length, frequency table, and packed bitstream into
    a single self-contained byte sequence.

    Args:
        text (str): The input text to compress.

    Returns:
        bytes: Header plus Huffman-encoded bitstream.
    """
    raw = text.encode("utf-8")
    if not raw:
        return b""

    freq_items = sorted(Counter(raw).items())
    orig_len = len(raw)

    # Header: 4-byte original length + 1-byte (unique_count - 1) + (byte, freq) table
    header = bytearray(struct.pack(">IB", orig_len, len(freq_items) - 1))
    for byte_val, freq in freq_items:
        header.extend(struct.pack(">BI", byte_val, freq))

    # Single-unique-byte inputs require no bitstream beyond orig_len and symbol
    if len(freq_items) == 1:
        return bytes(header)

    root = _build_huffman_tree(freq_items)
    codes = {}
    _generate_huffman_codes(root, "", codes)

    bitstring = "".join(codes[b] for b in raw)
    pad = (-len(bitstring)) % 8
    if pad:
        bitstring += "0" * pad

    nbytes = len(bitstring) // 8
    payload = int(bitstring, 2).to_bytes(nbytes, "big")
    return bytes(header) + payload


def level_2_decompress(data):
    """
    Decompresses self-contained Huffman-encoded bytes back into a UTF-8 string.

    Args:
        data (bytes): Compressed bytes produced by level_2_compress.

    Returns:
        str: The restored original string.
    """
    if not data:
        return ""

    orig_len, unique_minus_1 = struct.unpack_from(">IB", data, 0)
    num_unique = unique_minus_1 + 1
    offset = 5

    freq_items = []
    for _ in range(num_unique):
        byte_val, freq = struct.unpack_from(">BI", data, offset)
        freq_items.append((byte_val, freq))
        offset += 5

    if num_unique == 1:
        only_byte = freq_items[0][0]
        return (bytes((only_byte,)) * orig_len).decode("utf-8")

    freq_items.sort()
    root = _build_huffman_tree(freq_items)

    out = bytearray()
    node = root
    for byte_val in data[offset:]:
        for bit in _BYTE_TO_BITS[byte_val]:
            node = node[bit]
            if type(node) is int:
                out.append(node)
                if len(out) == orig_len:
                    return out.decode("utf-8")
                node = root

    return out.decode("utf-8")


# ==============================================================================
# LEVEL 3: Self-Contained 12-Bit LZW Dictionary Compression
# ==============================================================================
_LZW_MAX_DICT_SIZE = 4096
_SINGLE_BYTES = [bytes((i,)) for i in range(256)]
_BASE_ENC_DICT = {_SINGLE_BYTES[i]: i for i in range(256)}


def _pack_12bit_codes(codes):
    """
    Packs a sequence of 12-bit integer codes (0..4095) into bytes.
    Pairs of codes occupy 3 bytes; an odd trailing code occupies 2 bytes.

    Args:
        codes (list[int]): 12-bit LZW codes to pack.

    Returns:
        bytes: Compact bit-packed representation.
    """
    out = bytearray()
    n = len(codes)
    i = 0
    while i + 1 < n:
        c1 = codes[i]
        c2 = codes[i + 1]
        out.append(c1 >> 4)
        out.append(((c1 & 0x0F) << 4) | (c2 >> 8))
        out.append(c2 & 0xFF)
        i += 2

    if i < n:
        c1 = codes[i]
        out.append(c1 >> 4)
        out.append((c1 & 0x0F) << 4)

    return bytes(out)


def _unpack_12bit_codes(data):
    """
    Unpacks 12-bit integer codes produced by _pack_12bit_codes.

    Args:
        data (bytes): Bit-packed byte sequence.

    Returns:
        list[int]: Restored list of 12-bit LZW codes.
    """
    n = len(data)
    rem = n % 3
    if rem == 1:
        raise ValueError("Corrupted 12-bit LZW stream: invalid byte length.")

    codes = []
    limit = n - rem
    for i in range(0, limit, 3):
        b0 = data[i]
        b1 = data[i + 1]
        b2 = data[i + 2]
        codes.append((b0 << 4) | (b1 >> 4))
        codes.append(((b1 & 0x0F) << 8) | b2)

    if rem == 2:
        b0 = data[limit]
        b1 = data[limit + 1]
        codes.append((b0 << 4) | (b1 >> 4))

    return codes


def level_3_compress(text):
    """
    Compresses a string using 12-bit LZW dictionary coding over UTF-8 bytes.
    Stops adding entries once the dictionary reaches 4096 entries and bit-packs
    the resulting 12-bit codes.

    Args:
        text (str): The input text to compress.

    Returns:
        bytes: Bit-packed 12-bit LZW code stream.
    """
    raw = text.encode("utf-8")
    if not raw:
        return b""

    dictionary = _BASE_ENC_DICT.copy()
    next_code = 256
    codes = []
    w = b""

    for byte_val in raw:
        c = _SINGLE_BYTES[byte_val]
        wc = w + c
        if wc in dictionary:
            w = wc
        else:
            codes.append(dictionary[w])
            if next_code < _LZW_MAX_DICT_SIZE:
                dictionary[wc] = next_code
                next_code += 1
            w = c

    if w:
        codes.append(dictionary[w])

    return _pack_12bit_codes(codes)


def level_3_decompress(data):
    """
    Decompresses a bit-packed 12-bit LZW byte stream back into a UTF-8 string.

    Args:
        data (bytes): Compressed bytes produced by level_3_compress.

    Returns:
        str: The restored original string.
    """
    if not data:
        return ""

    codes = _unpack_12bit_codes(data)
    dictionary = _SINGLE_BYTES.copy()
    first = dictionary[codes[0]]
    out = bytearray(first)
    w = first

    for code in codes[1:]:
        if code < len(dictionary):
            entry = dictionary[code]
        elif code == len(dictionary):
            # KwKwK edge case where the emitted code is the entry being constructed
            entry = w + w[:1]
        else:
            raise ValueError(f"Invalid LZW code encountered: {code}")

        out.extend(entry)
        if len(dictionary) < _LZW_MAX_DICT_SIZE:
            dictionary.append(w + entry[:1])
        w = entry

    return out.decode("utf-8")
