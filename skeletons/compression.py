import random
import sys
import time

# NOTE: Use ONLY the Python standard library (no external packages).
# Standard compression modules (zlib, gzip, bz2, lzma) are STRICTLY FORBIDDEN!

# Change this to 1, 2, or 3 to test different levels
CURRENT_LEVEL = 1


# ==============================================================================
# LEVEL 1: Repetitive Data (Run-Length Encoding)
# ==============================================================================
def level_1_compress(text):
    """
    Level 1: The input consists of ASCII telemetry frames with long consecutive
    runs (length 10-45) of non-digit characters separated by newlines.

    Goal: Compress the text to <= 35.0% of its original UTF-8 byte size using
    Run-Length Encoding (RLE). Output must be self-contained bytes.

    Args:
        text: A string containing repetitive non-digit ASCII runs and newlines.

    Returns:
        bytes: The compressed byte representation of text.
    """
    # ==========================================
    # write your level 1 code here
    # ==========================================

    # Placeholder: pass-through UTF-8 encoding (100% ratio)
    return text.encode("utf-8")


def level_1_decompress(data):
    """
    Level 1: Reconstruct the exact original string from Level 1 compressed bytes.

    Goal: Losslessly decode the Run-Length Encoded bytes produced by
    level_1_compress without any external metadata.

    Args:
        data: Compressed bytes returned by level_1_compress.

    Returns:
        str: The exact original string (100% lossless).
    """
    # ==========================================
    # write your level 1 code here
    # ==========================================

    # Placeholder: pass-through UTF-8 decoding
    return data.decode("utf-8")


# ==============================================================================
# LEVEL 2: Skewed Character Frequencies (Huffman Coding)
# ==============================================================================
def level_2_compress(text):
    """
    Level 2: The input has ~50,000 characters across 64 distinct printable ASCII
    symbols with heavily skewed frequencies, and NO consecutive identical
    characters (so Run-Length Encoding will expand the data!).

    Goal: Compress the text to <= 55.0% of its original UTF-8 byte size using
    variable-length prefix coding (Huffman Coding). Remember to pack the
    codebook/tree header inside the returned bytes so decompression is
    self-contained!

    Args:
        text: A string with skewed symbol frequencies and no consecutive runs.

    Returns:
        bytes: Self-contained compressed bytes (header + bit-packed payload).
    """
    # ==========================================
    # write your level 2 code here
    # ==========================================

    # Placeholder: pass-through UTF-8 encoding (100% ratio)
    return text.encode("utf-8")


def level_2_decompress(data):
    """
    Level 2: Reconstruct the exact original string from Level 2 compressed bytes.

    Goal: Parse your self-contained header/tree from data and decode the
    bit-packed Huffman stream back into the exact original string.

    Args:
        data: Compressed bytes returned by level_2_compress.

    Returns:
        str: The exact original string (100% lossless).
    """
    # ==========================================
    # write your level 2 code here
    # ==========================================

    # Placeholder: pass-through UTF-8 decoding
    return data.decode("utf-8")


# ==============================================================================
# LEVEL 3: Structured Text & Repeated Patterns (LZW / LZ77)
# ==============================================================================
def level_3_compress(text):
    """
    Level 3: The input has ~100,000 characters of structured server logs, JSON
    records, and configuration blocks across ~80 distinct ASCII characters.
    Because its 0th-order character entropy is >= 4.8 bits/char, character-level
    Huffman coding cannot get below ~60%.

    Goal: Exploit repeated multi-character phrases, keys, and templates using
    dictionary or sliding-window compression (LZW or LZ77) to achieve <= 40.0%
    of the original UTF-8 byte size within the 3.0s combined time limit.

    Args:
        text: A ~100,000-character structured text string.

    Returns:
        bytes: Self-contained compressed bytes.
    """
    # ==========================================
    # write your level 3 code here
    # ==========================================

    # Placeholder: pass-through UTF-8 encoding (100% ratio)
    return text.encode("utf-8")


def level_3_decompress(data):
    """
    Level 3: Reconstruct the exact original string from Level 3 compressed bytes.

    Goal: Decode the LZW or LZ77 byte stream back into the exact original
    string within the 3.0s combined compress + decompress time limit.

    Args:
        data: Compressed bytes returned by level_3_compress.

    Returns:
        str: The exact original string (100% lossless).
    """
    # ==========================================
    # write your level 3 code here
    # ==========================================

    # Placeholder: pass-through UTF-8 decoding
    return data.decode("utf-8")


# ==============================================================================
# SIMULATION TESTERS (Pre-implemented)
# ==============================================================================
_FORBIDDEN_MODULES = ("zlib", "gzip", "bz2", "lzma")


def _detect_forbidden_module(fn_list, pre_modules):
    """Detects whether any forbidden compression module was imported or referenced."""
    new_modules = set(sys.modules) - pre_modules
    for mod in _FORBIDDEN_MODULES:
        if mod in new_modules:
            return mod
    for fn in fn_list:
        fn_globals = getattr(fn, "__globals__", {})
        for name, obj in fn_globals.items():
            if name in _FORBIDDEN_MODULES:
                return name
            obj_name = getattr(obj, "__name__", None)
            obj_mod = getattr(obj, "__module__", None)
            if obj_name in _FORBIDDEN_MODULES:
                return obj_name
            if obj_mod in _FORBIDDEN_MODULES:
                return obj_mod
    return None


def _generate_level_1_text():
    """Generates ~20,000 chars of repetitive ASCII telemetry frames."""
    random.seed(42)
    chars = [".", "#", "=", "-", "+", "*", " "]
    rows = []
    total_len = 0
    prev = None
    while total_len < 20000:
        row_parts = []
        for _ in range(random.randint(2, 4)):
            ch = random.choice([c for c in chars if c != prev])
            run_len = random.randint(10, 45)
            row_parts.append(ch * run_len)
            prev = ch
        row = "".join(row_parts)
        rows.append(row)
        total_len += len(row) + 1
    text = "\n".join(rows)
    random.seed()
    return text


def _generate_level_2_text():
    """Generates ~50,000 chars with skewed frequencies and no consecutive repeats."""
    random.seed(42)
    alphabet = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQR0123456789.,_-!?:;/ ")
    raw_weights = (
        [26.0, 19.0, 15.0, 11.0, 7.0]
        + [3.5, 2.8, 2.2, 1.8, 1.4, 1.1]
        + [0.07] * 53
    )
    idx_map = {ch: i for i, ch in enumerate(alphabet)}
    buf = []
    prev = None
    for _ in range(50000):
        if prev is None:
            ch = random.choices(alphabet, weights=raw_weights, k=1)[0]
        else:
            w = raw_weights.copy()
            w[idx_map[prev]] = 0.0
            ch = random.choices(alphabet, weights=w, k=1)[0]
        buf.append(ch)
        prev = ch
    text = "".join(buf)
    random.seed()
    return text


def _generate_level_3_text():
    """Generates ~100,000 chars of structured logs, JSON records, and config blocks."""
    random.seed(42)
    services = [
        "AuthGatewayService", "BillingLedgerAPI", "CacheShardManager",
        "DataPipelineWorker", "EdgeRouterProxy", "KafkaStreamConsumer",
        "MetricsAggregator", "QueryPlannerNode",
    ]
    regions = ["US-EAST-1", "US-WEST-2", "EU-CENTRAL-1", "AP-NORTHEAST-1"]
    levels = ["INFO", "WARN", "ERROR", "DEBUG"]
    methods = ["GET", "POST", "PUT", "DELETE"]
    statuses = [200, 201, 400, 404, 429, 500, 503]
    endpoints = [
        "/api/v2/users/profile?include=roles&fmt=json",
        "/api/v2/orders/checkout#confirm?retry=0&sync=true",
        "/api/v1/metrics/timeseries?window=15m&agg=p99",
        "/api/v3/tokens/refresh?scope=read+write&ttl=3600",
    ]
    messages = [
        "CircuitBreaker OPEN; fallback cache hit (stale=false, age_ms=142)",
        "Checkpoint flushed [wal_seq=98421, dirty_pages=384, crc32=0x7F3A9C1B]",
        "Connection pool saturated: active=128/128, queued=47, wait_p95=83.4ms",
        "TLS handshake completed: cipher=TLS_AES_256_GCM_SHA384, alpn=h2",
    ]
    config_blocks = [
        "[cluster.node_config]\nhost=prod-worker-07.internal:8443\ntls_mode=STRICT\nmax_conns=2048\nretry_backoff=150ms\n",
        "[storage.wal_engine]\nsync_interval_ms=250\ncompression_codec=NONE\nsegment_mb=64\nchecksum_algo=CRC32C\n",
        "[telemetry.exporter]\nendpoint=https://otel-collector.mesh:4317/v1/traces\nsample_rate=0.25\nbatch_limit=512\n",
    ]

    chunks = []
    total_len = 0
    while total_len < 100000:
        kind = random.randint(0, 2)
        svc = random.choice(services)
        reg = random.choice(regions)
        lvl = random.choice(levels)
        mth = random.choice(methods)
        st = random.choice(statuses)
        ep = random.choice(endpoints)
        msg = random.choice(messages)
        ts_h = random.randint(10, 15)
        ts_m = random.choice([10, 12, 15, 18, 22])
        ts_s = random.choice([0, 15, 30, 45])
        ms = random.choice([105, 240, 385, 512, 740, 899])
        if kind == 0:
            line = (
                f"2026-04-12T{ts_h:02d}:{ts_m:02d}:{ts_s:02d}.{ms:03d}Z"
                f"|{lvl}|{reg}|{svc}|req={mth} {ep}|status={st}|msg=\"{msg}\"\n"
            )
        elif kind == 1:
            line = (
                f"{{\"ts\":\"2026-04-12T{ts_h:02d}:{ts_m:02d}:{ts_s:02d}Z\","
                f"\"lvl\":\"{lvl}\",\"svc\":\"{svc}\",\"reg\":\"{reg}\","
                f"\"http\":\"{mth} {ep}\",\"code\":{st},\"note\":\"{msg}\"}}\n"
            )
        else:
            cfg = random.choice(config_blocks)
            line = f"# Block #{random.randint(1, 8):02d} [{svc}@{reg}]\n{cfg}"
        chunks.append(line)
        total_len += len(line)
    text = "".join(chunks)
    random.seed()
    return text


def _get_level_hint(target_ratio):
    """Returns a level-appropriate optimization hint based on target_ratio."""
    if target_ratio <= 35.0:
        return "Hint: Collapse consecutive identical characters into (count, char) pairs using Run-Length Encoding."
    if target_ratio <= 40.0:
        return "Hint: Use LZW (12-16 bit codes) or LZ77 (sliding window + hash table) to replace repeated phrases."
    return "Hint: Build a Huffman tree, pack variable-length bit codes into bytes, and store a compact codebook header."


def evaluate_compression(original_text, compress_fn, decompress_fn, target_ratio, time_limit=None):
    """Evaluates lossless correctness, compression ratio, and runtime."""
    pre_modules = set(sys.modules)
    forbidden = _detect_forbidden_module([compress_fn, decompress_fn], pre_modules)
    if forbidden:
        print(
            f"Status: FAILED. Forbidden compression module '{forbidden}' detected! "
            "Write your own algorithm using only the Python standard library."
        )
        return

    orig_bytes = len(original_text.encode("utf-8"))

    t0 = time.perf_counter()
    try:
        compressed = compress_fn(original_text)
    except Exception as e:
        print(f"Compression algorithm error: {e}")
        return
    t1 = time.perf_counter()

    forbidden = _detect_forbidden_module([compress_fn, decompress_fn], pre_modules)
    if forbidden:
        print(
            f"Status: FAILED. Forbidden compression module '{forbidden}' detected! "
            "Write your own algorithm using only the Python standard library."
        )
        return

    if not isinstance(compressed, (bytes, bytearray)):
        print(f"Status: FAILED. compress must return bytes or bytearray, got {type(compressed).__name__}.")
        return

    t2 = time.perf_counter()
    try:
        decompressed = decompress_fn(bytes(compressed))
    except Exception as e:
        print(f"Decompression algorithm error: {e}")
        return
    t3 = time.perf_counter()

    forbidden = _detect_forbidden_module([compress_fn, decompress_fn], pre_modules)
    if forbidden:
        print(
            f"Status: FAILED. Forbidden compression module '{forbidden}' detected! "
            "Write your own algorithm using only the Python standard library."
        )
        return

    if not isinstance(decompressed, str):
        print(f"Status: FAILED. decompress must return str, got {type(decompressed).__name__}.")
        return

    comp_bytes = len(compressed)
    ratio = (comp_bytes / orig_bytes) * 100.0 if orig_bytes > 0 else 100.0
    space_saved = 100.0 - ratio
    comp_time = t1 - t0
    decomp_time = t3 - t2
    total_time = comp_time + decomp_time

    print(f"Original Size:   {orig_bytes:,} bytes ({len(original_text):,} chars)")
    print(f"Compressed Size: {comp_bytes:,} bytes")
    print(f"Compression Ratio: {ratio:.2f}% (Target: <= {target_ratio:.1f}%)")
    print(f"Space Saved:     {space_saved:.2f}%")
    print(f"Execution Time:  {total_time:.4f}s (compress: {comp_time:.4f}s, decompress: {decomp_time:.4f}s)")

    if decompressed != original_text:
        min_len = min(len(original_text), len(decompressed))
        mismatch_idx = next(
            (i for i in range(min_len) if original_text[i] != decompressed[i]),
            min_len,
        )
        orig_ch = repr(original_text[mismatch_idx]) if mismatch_idx < len(original_text) else "<EOF>"
        dec_ch = repr(decompressed[mismatch_idx]) if mismatch_idx < len(decompressed) else "<EOF>"
        print(
            f"Status: FAILED. Output is NOT lossless! "
            f"Length: expected {len(original_text)}, got {len(decompressed)}. "
            f"First mismatch at index {mismatch_idx}: expected {orig_ch}, got {dec_ch}."
        )
        return

    if time_limit is not None and total_time > time_limit:
        print(f"Status: FAILED. Exceeded time limit of {time_limit:.2f}s (took {total_time:.4f}s).")
        print("Hint: Use a dictionary / hash table for O(1) lookups instead of linear scanning.")
        return

    if ratio > target_ratio:
        print(f"Status: FAILED. Compression ratio {ratio:.2f}% exceeds target <= {target_ratio:.1f}%.")
        print(_get_level_hint(target_ratio))
        return

    print("Status: PASSED!")


def run_level_1():
    print("--- LEVEL 1: Repetitive Data (Run-Length Encoding) ---")
    text = _generate_level_1_text()
    print(f"Preview: {repr(text[:80])}")
    evaluate_compression(text, level_1_compress, level_1_decompress, target_ratio=35.0)


def run_level_2():
    print("--- LEVEL 2: Skewed Character Frequencies (Huffman Coding) ---")
    text = _generate_level_2_text()
    print(f"Preview: {repr(text[:80])}")
    evaluate_compression(text, level_2_compress, level_2_decompress, target_ratio=55.0)


def run_level_3():
    print("--- LEVEL 3: Structured Text & Repeated Patterns (LZW / LZ77) ---")
    text = _generate_level_3_text()
    print(f"Preview: {repr(text[:80])}")
    evaluate_compression(text, level_3_compress, level_3_decompress, target_ratio=40.0, time_limit=3.0)


if __name__ == "__main__":
    if CURRENT_LEVEL == 1:
        run_level_1()
    elif CURRENT_LEVEL == 2:
        run_level_2()
    elif CURRENT_LEVEL == 3:
        run_level_3()
    else:
        print("Invalid CURRENT_LEVEL selected.")
