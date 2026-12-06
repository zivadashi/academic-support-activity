from collections import Counter
import math
import random
import re


# ==============================================================================
# SHARED CONSTANTS & LANGUAGE MODEL
# ==============================================================================
# Standard English letter probabilities ('a' through 'z'), summing to ~1.0.
_ENGLISH_FREQ = (
    0.08167,  # a
    0.01492,  # b
    0.02782,  # c
    0.04253,  # d
    0.12702,  # e
    0.02228,  # f
    0.02015,  # g
    0.06094,  # h
    0.06966,  # i
    0.00153,  # j
    0.00772,  # k
    0.04025,  # l
    0.02406,  # m
    0.06749,  # n
    0.07507,  # o
    0.01929,  # p
    0.00095,  # q
    0.05987,  # r
    0.06327,  # s
    0.09056,  # t
    0.02758,  # u
    0.00978,  # v
    0.02360,  # w
    0.00150,  # x
    0.01974,  # y
    0.00074,  # z
)

# Common lowercase English words (as ASCII bytes) for fast Level 3 scoring.
_COMMON_WORDS = frozenset((
    b"the", b"be", b"to", b"of", b"and", b"a", b"in", b"that", b"have", b"i",
    b"it", b"for", b"not", b"on", b"with", b"he", b"as", b"you", b"do", b"at",
    b"this", b"but", b"his", b"by", b"from", b"they", b"we", b"say", b"her", b"she",
    b"or", b"an", b"will", b"my", b"one", b"all", b"would", b"there", b"their", b"what",
    b"so", b"up", b"out", b"if", b"about", b"who", b"get", b"which", b"go", b"me",
    b"when", b"make", b"can", b"like", b"time", b"no", b"just", b"him", b"know", b"take",
    b"people", b"into", b"year", b"your", b"good", b"some", b"could", b"them", b"see",
    b"other", b"than", b"then", b"now", b"look", b"only", b"come", b"its", b"over",
    b"think", b"also", b"back", b"after", b"use", b"two", b"how", b"our", b"work",
    b"first", b"well", b"way", b"even", b"new", b"want", b"because", b"any", b"these",
    b"give", b"day", b"most", b"us", b"is", b"are", b"was", b"were", b"been", b"being",
    b"has", b"had", b"did", b"does", b"doing", b"made", b"may", b"might", b"must",
    b"shall", b"should", b"very", b"much", b"more", b"many", b"such",
    b"where", b"while", b"before", b"through", b"between", b"under", b"around",
    b"during", b"without", b"within", b"along", b"across", b"against", b"until",
    b"each", b"every", b"both", b"few", b"several", b"another", b"same", b"own",
    b"long", b"great", b"little", b"large", b"small", b"high", b"low", b"early",
    b"late", b"young", b"old", b"right", b"left", b"next", b"last", b"still", b"never",
    b"always", b"often", b"sometimes", b"here", b"away", b"again", b"once", b"yet",
    b"too", b"almost", b"already", b"enough", b"quite", b"rather", b"however",
    b"although", b"though", b"since", b"unless", b"whether", b"those",
    b"things", b"thing", b"place", b"world", b"life", b"hand", b"part", b"child",
    b"eye", b"woman", b"man", b"system", b"case", b"point", b"week", b"group",
    b"number", b"fact", b"home", b"water", b"room", b"mother", b"area", b"money",
    b"story", b"month", b"book", b"word", b"study", b"light", b"night", b"morning",
    b"evening", b"earth", b"city", b"house", b"tree", b"river", b"mountain", b"ocean",
    b"wind", b"rain", b"sun", b"star", b"road", b"bridge", b"field", b"stone", b"wood",
    b"paper", b"music", b"voice", b"sound", b"color", b"form", b"line", b"name",
    b"need", b"feel", b"seem", b"leave", b"call", b"keep", b"let", b"begin",
    b"help", b"talk", b"turn", b"start", b"show", b"hear", b"play", b"run", b"move",
    b"live", b"believe", b"hold", b"bring", b"happen", b"write", b"provide", b"sit",
    b"stand", b"lose", b"pay", b"meet", b"include", b"continue", b"set", b"learn",
    b"change", b"lead", b"understand", b"watch", b"follow", b"stop", b"create",
    b"speak", b"read", b"allow", b"add", b"spend", b"grow", b"open", b"walk", b"win",
    b"offer", b"remember", b"love", b"consider", b"appear", b"buy", b"wait", b"serve",
    b"send", b"expect", b"build", b"stay", b"fall", b"cut", b"reach", b"remain",
    b"suggest", b"raise", b"pass", b"sell", b"require", b"report", b"decide", b"pull",
))

# ~7,000-character self-contained general English prose reference text for
# training the character-and-boundary n-gram model used in Level 3.
_ENGLISH_REFERENCE_TEXT = (
    "Across the quiet valley, the morning mist lingered above the riverbanks "
    "before slowly lifting toward the pine ridges. Travelers along the stone "
    "road often paused at the old wooden bridge to watch small boats drift "
    "past reed beds and willow branches. In nearby villages, bakers opened "
    "their shutters early, filling the narrow lanes with the warm scent of "
    "hearth bread and roasted grain. People walked briskly to market stalls "
    "carrying woven baskets, trading news about the weather, the harvest, "
    "and distant towns beyond the hills. Every season brought its own rhythm "
    "to the countryside: spring thawed the high streams, summer lengthened "
    "the golden afternoons, autumn painted the orchards with amber and red, "
    "and winter quieted the fields beneath a crisp blanket of frost.\n\n"
    "In great cities, libraries and workshops have long served as gathering "
    "places for curious minds. Scholars compare manuscripts beside tall "
    "windows, checking dates, margins, and faint ink annotations left by "
    "earlier readers. Meanwhile, craftspeople shape metal, glass, and timber "
    "with patient precision, turning raw materials into clocks, lenses, "
    "musical instruments, and sturdy ships. When a new bridge or aqueduct is "
    "planned, surveyors measure angles across uneven ground, engineers "
    "calculate loads and arches, and masons fit each block so the structure "
    "can endure decades of heavy rain and passing wagons. Progress rarely "
    "arrives in a single dramatic leap; more often, it grows through small "
    "improvements tested carefully over many years.\n\n"
    "Observing the natural world requires both patience and careful record "
    "keeping. Naturalists who study migrating birds note the exact week when "
    "flocks return from southern coasts, how wind direction affects their "
    "flight altitude, and which seeds or insects sustain them along the way. "
    "Botanists press leaves and blossoms between sheets of dry paper, "
    "labeling each specimen with the altitude, soil type, and local rainfall. "
    "Astronomers wait for clear, moonless nights far from city lanterns so "
    "they can chart faint stars, track planetary motion, and measure how "
    "jupiter and saturn move slowly against fixed constellations. Even a "
    "ordinary garden reveals surprising complexity when examined closely: "
    "earthworms aerate the dark soil, bees navigate by ultraviolet patterns "
    "on petals, and lichens gradually weather bare quartz and granite.\n\n"
    "Language itself evolves continuously as communities meet, exchange "
    "goods, and tell stories around evening fires. Words borrowed from "
    "sailors, merchants, weavers, and scholars blend together over "
    "generations, giving speakers flexible ways to express subtle ideas. "
    "A single sentence can convey dry humor, quiet grief, urgent warning, or "
    "patient instruction depending on word choice and cadence. Writers "
    "revise their drafts to remove clutter, seeking verbs that carry clear "
    "action and nouns that evoke concrete images rather than vague slogans. "
    "Good letters and essays feel effortless to read precisely because their "
    "authors took the trouble to organize every paragraph with care.\n\n"
    "At sea, navigation once depended entirely on steady hands, magnetic "
    "compasses, sandglasses, and practiced eyes watching the horizon. Crews "
    "adjusted canvas sails as squalls approached, coiled hemp ropes neatly on "
    "oak decks, and listened to the creak of rigging against shifting gusts. "
    "Lookouts scanned for rocky shoals, drifting kelp, or the distant beam of "
    "a coastal lighthouse. When fog settled thickly over cold water, bells "
    "and horns guided vessels safely toward deep harbors. Accurate charts and "
    "reliable timekeepers eventually transformed ocean voyages from hazardous "
    "gambles into predictable schedules linking continents and islands.\n\n"
    "Modern life relies on countless quiet systems working seamlessly in the "
    "background. Underground pipes deliver clean drinking water to kitchens "
    "and hospitals; electrical grids balance supply and demand second by "
    "second as factories start and streetlights flicker on at dusk; postal "
    "routes and fiber cables carry messages across oceans in moments. "
    "Whenever a storm knocks down power lines or floods a railway junction, "
    "repair crews work through the night to restore normal service before "
    "dawn. Most citizens notice these networks only when something breaks, "
    "yet maintaining them demands constant vigilance, clear documentation, "
    "and thoughtful planning for future growth.\n\n"
    "Questions about justice, education, and civic duty remain just as vital "
    "today as they were centuries ago. Communities thrive when neighbors "
    "listen respectfully, examine evidence before jumping to conclusions, "
    "and invest in schools, parks, and public clinics for everyone. Young "
    "students learn quickly when encouraged to ask bold questions, build "
    "simple models with their own hands, and explain their reasoning aloud "
    "to peers. Mistakes are not failures to hide; rather, they serve as "
    "useful signposts showing where an assumption needs closer inspection. "
    "By combining curiosity with discipline, ordinary people repeatedly "
    "solve hard problems that once seemed completely beyond reach.\n\n"
    "Evening settles gently over the coastal town as fishing boats return to "
    "the harbor wall and lanterns glow along the pier. Families gather around "
    "wooden tables to share soup, baked fish, crusty bread, and stories from "
    "the day. Children trace constellations through the attic window while "
    "crickets chirp steadily in the tall grass outside. Soon the streets grow "
    "calm, waves lap softly against the stone quay, and another quiet cycle "
    "of work, rest, and discovery prepares to begin again tomorrow morning."
)


def _find_caesar_shift(letter_indices):
    """
    Finds the most likely Caesar shift (0..25) for a sequence of letter indices
    using the Chi-squared statistic against standard English frequencies.

    Args:
        letter_indices (list[int]): Letter indices in 0..25 ('a'..'z').

    Returns:
        int: Estimated encryption shift s in 0..25 such that
            plaintext_idx = (cipher_idx - s) % 26.
    """
    total = len(letter_indices)
    if total == 0:
        return 0

    counts = [0] * 26
    for idx in letter_indices:
        counts[idx] += 1

    best_shift = 0
    best_chi2 = float("inf")
    for shift in range(26):
        chi2 = 0.0
        for p_idx in range(26):
            observed = counts[(p_idx + shift) % 26]
            expected = total * _ENGLISH_FREQ[p_idx]
            diff = observed - expected
            chi2 += (diff * diff) / expected
        if chi2 < best_chi2:
            best_chi2 = chi2
            best_shift = shift

    return best_shift


def _apply_shifts(text, shifts):
    """
    Decrypts ASCII letters in text using a repeating sequence of Caesar shifts,
    preserving case and leaving all non-ASCII-letter characters untouched.

    Args:
        text (str): The encrypted input text.
        shifts (list[int]): Repeating encryption shifts (0..25) applied to
            successive ASCII alphabetic characters.

    Returns:
        str: Decrypted text.
    """
    key_len = len(shifts)
    if key_len == 0:
        return text

    out = []
    alpha_pos = 0
    for ch in text:
        code = ord(ch)
        if 65 <= code <= 90:
            shift = shifts[alpha_pos % key_len]
            out.append(chr(((code - 65 - shift) % 26) + 65))
            alpha_pos += 1
        elif 97 <= code <= 122:
            shift = shifts[alpha_pos % key_len]
            out.append(chr(((code - 97 - shift) % 26) + 97))
            alpha_pos += 1
        else:
            out.append(ch)
    return "".join(out)


# ==============================================================================
# LEVEL 1: Caesar Cipher
# ==============================================================================
def level_1_caesar(ciphertext):
    """
    Decrypts a Caesar cipher by scoring all 26 shifts with Chi-squared
    letter frequency analysis and choosing the minimum Chi-squared shift.

    Args:
        ciphertext (str): Caesar-encrypted ASCII text.

    Returns:
        str: The decrypted plaintext with original case and non-letters intact.
    """
    letter_indices = []
    for ch in ciphertext:
        code = ord(ch)
        if 65 <= code <= 90:
            letter_indices.append(code - 65)
        elif 97 <= code <= 122:
            letter_indices.append(code - 97)

    if not letter_indices:
        return ciphertext

    shift = _find_caesar_shift(letter_indices)
    return _apply_shifts(ciphertext, [shift])


# ==============================================================================
# LEVEL 2: Vigenere Cipher
# ==============================================================================
def _index_of_coincidence(column):
    """
    Computes the Index of Coincidence for a sequence of letter indices (0..25).

    Args:
        column (list[int]): Letter indices belonging to one key column.

    Returns:
        float: Index of Coincidence in [0.0, 1.0].
    """
    n = len(column)
    if n < 2:
        return 0.0

    counts = [0] * 26
    for idx in column:
        counts[idx] += 1

    numerator = 0
    for c in counts:
        if c > 1:
            numerator += c * (c - 1)
    return numerator / (n * (n - 1))


def level_2_vigenere(ciphertext):
    """
    Decrypts a Vigenere cipher with unknown keyword and length (2..12).
    Estimates key length via Index of Coincidence across candidate column
    splits (selecting the smallest period peaking near English IoC ~0.066 to
    avoid multiples such as 2L), then cracks each column independently using
    Chi-squared Caesar analysis. Keyword index advances only on ASCII letters.

    Args:
        ciphertext (str): Vigenere-encrypted ASCII text.

    Returns:
        str: The decrypted plaintext with original case and non-letters intact.
    """
    letter_indices = []
    for ch in ciphertext:
        code = ord(ch)
        if 65 <= code <= 90:
            letter_indices.append(code - 65)
        elif 97 <= code <= 122:
            letter_indices.append(code - 97)

    n = len(letter_indices)
    if n == 0:
        return ciphertext
    if n < 4:
        return _apply_shifts(ciphertext, [_find_caesar_shift(letter_indices)])

    max_candidate_len = min(12, n // 2)
    ioc_by_len = {}
    for key_len in range(2, max_candidate_len + 1):
        col_iocs = [
            _index_of_coincidence(letter_indices[offset::key_len])
            for offset in range(key_len)
        ]
        ioc_by_len[key_len] = sum(col_iocs) / key_len

    max_ioc = max(ioc_by_len.values())
    # Pick the smallest L whose average IoC sits cleanly near the peak (~0.066)
    # so multiples like 2L do not supersede the fundamental period L.
    threshold = max(0.055, max_ioc - 0.008)
    best_len = None
    for key_len in range(2, max_candidate_len + 1):
        if ioc_by_len[key_len] >= threshold:
            best_len = key_len
            break

    if best_len is None:
        best_len = max(ioc_by_len, key=ioc_by_len.get)

    shifts = [
        _find_caesar_shift(letter_indices[offset::best_len])
        for offset in range(best_len)
    ]
    return _apply_shifts(ciphertext, shifts)


# ==============================================================================
# LEVEL 3: Monoalphabetic Substitution Cipher
# ==============================================================================
_ALPHABET_SIZE = 27  # 0..25 for 'a'..'z', 26 for collapsed word boundaries
_SPACE_SYM = 26
_LOWER_ALPHA = "abcdefghijklmnopqrstuvwxyz"


def _encode_with_boundaries(text):
    """
    Converts text into integer symbols in 0..26, mapping ASCII letters to
    0..25 and collapsing runs of non-letters into a single boundary symbol 26.

    Args:
        text (str): Input string to encode.

    Returns:
        list[int]: Symbol sequence flanked by boundary symbols.
    """
    seq = [_SPACE_SYM]
    prev_space = True
    for ch in text:
        code = ord(ch)
        if 65 <= code <= 90:
            seq.append(code - 65)
            prev_space = False
        elif 97 <= code <= 122:
            seq.append(code - 97)
            prev_space = False
        elif not prev_space:
            seq.append(_SPACE_SYM)
            prev_space = True

    if not prev_space:
        seq.append(_SPACE_SYM)
    return seq


def _build_ngram_tables(reference_text):
    """
    Builds flat log-probability lookup tables for 27-symbol bigrams (729) and
    trigrams (19,683) from an English reference passage.

    Args:
        reference_text (str): Clean English reference prose.

    Returns:
        tuple[list[float], list[float]]: Flat bigram and trigram log-prob tables.
    """
    seq = _encode_with_boundaries(reference_text)
    bi_counts = [0] * (_ALPHABET_SIZE * _ALPHABET_SIZE)
    tri_counts = [0] * (_ALPHABET_SIZE * _ALPHABET_SIZE * _ALPHABET_SIZE)

    n = len(seq)
    for i in range(n - 1):
        bi_counts[seq[i] * _ALPHABET_SIZE + seq[i + 1]] += 1
    for i in range(n - 2):
        tri_counts[(seq[i] * _ALPHABET_SIZE + seq[i + 1]) * _ALPHABET_SIZE + seq[i + 2]] += 1

    bi_alpha = 0.1
    bi_denom = (n - 1) + bi_alpha * (_ALPHABET_SIZE * _ALPHABET_SIZE)
    bi_table = [math.log((c + bi_alpha) / bi_denom) for c in bi_counts]

    tri_alpha = 0.05
    tri_denom = (n - 2) + tri_alpha * (_ALPHABET_SIZE * _ALPHABET_SIZE * _ALPHABET_SIZE)
    tri_table = [math.log((c + tri_alpha) / tri_denom) for c in tri_counts]

    return bi_table, tri_table


_BI_TABLE, _TRI_TABLE = _build_ngram_tables(_ENGLISH_REFERENCE_TEXT)
_FREQ_ORDER_INDICES = sorted(range(26), key=lambda i: _ENGLISH_FREQ[i], reverse=True)
_ALL_LETTER_PAIRS = tuple((a, b) for a in range(26) for b in range(a + 1, 26))
_LOWER_BYTES = b"abcdefghijklmnopqrstuvwxyz"


def _swap_ngram_delta(a, b, key, letter_bis, letter_tris, bi_table, tri_table):
    """
    Computes the exact change in bigram + trigram log-probability score if
    key[a] and key[b] are swapped.

    Args:
        a (int): First cipher symbol (0..25).
        b (int): Second cipher symbol (0..25).
        key (list[int]): Current length-27 mapping (key[cipher_sym] = plain_sym).
        letter_bis (list[list[tuple[int, int, int]]]): Bigrams indexed by cipher letter.
        letter_tris (list[list[tuple[int, int, int, int]]]): Trigrams indexed by cipher letter.
        bi_table (list[float]): Flat bigram log-probability table.
        tri_table (list[float]): Flat trigram log-probability table.

    Returns:
        float: Score delta (new_score - old_score).
    """
    pa = key[a]
    pb = key[b]
    delta = 0.0

    for u, v, cnt in letter_bis[a]:
        if u != b and v != b:
            old_s = bi_table[key[u] * 27 + key[v]]
            nu = pb if u == a else key[u]
            nv = pb if v == a else key[v]
            delta += (bi_table[nu * 27 + nv] - old_s) * cnt
    for u, v, cnt in letter_bis[b]:
        old_s = bi_table[key[u] * 27 + key[v]]
        nu = pa if u == b else (pb if u == a else key[u])
        nv = pa if v == b else (pb if v == a else key[v])
        delta += (bi_table[nu * 27 + nv] - old_s) * cnt

    for u, v, w, cnt in letter_tris[a]:
        if u != b and v != b and w != b:
            old_s = tri_table[(key[u] * 27 + key[v]) * 27 + key[w]]
            nu = pb if u == a else key[u]
            nv = pb if v == a else key[v]
            nw = pb if w == a else key[w]
            delta += (tri_table[(nu * 27 + nv) * 27 + nw] - old_s) * cnt
    for u, v, w, cnt in letter_tris[b]:
        old_s = tri_table[(key[u] * 27 + key[v]) * 27 + key[w]]
        nu = pa if u == b else (pb if u == a else key[u])
        nv = pa if v == b else (pb if v == a else key[v])
        nw = pa if w == b else (pb if w == a else key[w])
        delta += (tri_table[(nu * 27 + nv) * 27 + nw] - old_s) * cnt

    return delta


def _score_word_bonus(key, word_items):
    """
    Computes the common-word match bonus for a candidate decryption key.

    Args:
        key (list[int]): Length-27 mapping (key[cipher_sym] = plain_sym).
        word_items (list[tuple[bytes, int]]): Unique lowercase cipher words and counts.

    Returns:
        float: Weighted common-word match bonus.
    """
    trans = bytes.maketrans(_LOWER_BYTES, bytes(97 + key[i] for i in range(26)))
    bonus = 0.0
    common = _COMMON_WORDS
    for cword, cnt in word_items:
        pword = cword.translate(trans)
        if pword in common:
            wlen = len(pword)
            weight = 1.5 if wlen == 1 else (3.5 * wlen)
            bonus += weight * cnt
    return bonus


def _polish_hill_climb(key, letter_bis, letter_tris, bi_table, tri_table, word_items, base_ngram):
    """
    Runs steepest-ascent pairwise swap hill climbing optimizing the combined
    bigram + trigram log-probability score and common-word match bonus.

    Args:
        key (list[int]): Mutable length-27 decryption key modified in place.
        letter_bis (list[list[tuple[int, int, int]]]): Bigrams indexed by cipher letter.
        letter_tris (list[list[tuple[int, int, int, int]]]): Trigrams indexed by cipher letter.
        bi_table (list[float]): Flat bigram log-probability table.
        tri_table (list[float]): Flat trigram log-probability table.
        word_items (list[tuple[bytes, int]]): Unique cipher words and their counts.
        base_ngram (float): Current n-gram score of key.

    Returns:
        tuple[list[int], float]: Optimized key and its combined total score.
    """
    cur_ngram = base_ngram
    cur_word = _score_word_bonus(key, word_items)
    cur_total = cur_ngram + cur_word

    while True:
        best_delta_total = 1e-9
        best_pair = None
        best_ngram = cur_ngram
        best_word = cur_word

        for a, b in _ALL_LETTER_PAIRS:
            delta_ng = _swap_ngram_delta(
                a, b, key, letter_bis, letter_tris, bi_table, tri_table
            )
            key[a], key[b] = key[b], key[a]
            new_word = _score_word_bonus(key, word_items)
            key[a], key[b] = key[b], key[a]

            cand_ngram = cur_ngram + delta_ng
            delta_total = (cand_ngram + new_word) - cur_total
            if delta_total > best_delta_total:
                best_delta_total = delta_total
                best_pair = (a, b)
                best_ngram = cand_ngram
                best_word = new_word

        if best_pair is None:
            break

        a, b = best_pair
        key[a], key[b] = key[b], key[a]
        cur_ngram = best_ngram
        cur_word = best_word
        cur_total = cur_ngram + cur_word

    return key, cur_total


def level_3_substitution(ciphertext):
    """
    Decrypts a monoalphabetic substitution cipher using deterministic seeded
    Simulated Annealing with random restarts and steepest-ascent polishing,
    optimizing a character-and-boundary bigram/trigram log-probability model
    combined with a common-word match bonus.

    Args:
        ciphertext (str): Monoalphabetic substitution-encrypted ASCII text.

    Returns:
        str: The decrypted plaintext with original case and non-letters intact.
    """
    seq = _encode_with_boundaries(ciphertext)
    alpha_counts = [0] * 26
    has_alpha = False
    for sym in seq:
        if sym < 26:
            alpha_counts[sym] += 1
            has_alpha = True

    if not has_alpha:
        return ciphertext

    # Collect unique bigram and trigram frequencies for fast incremental deltas.
    bi_freq = Counter((seq[i], seq[i + 1]) for i in range(len(seq) - 1))
    tri_freq = Counter((seq[i], seq[i + 1], seq[i + 2]) for i in range(len(seq) - 2))

    unique_bis = [(u, v, cnt) for (u, v), cnt in bi_freq.items()]
    unique_tris = [(u, v, w, cnt) for (u, v, w), cnt in tri_freq.items()]

    letter_bis = [[] for _ in range(26)]
    for u, v, cnt in unique_bis:
        if u < 26:
            letter_bis[u].append((u, v, cnt))
        if v < 26 and v != u:
            letter_bis[v].append((u, v, cnt))

    letter_tris = [[] for _ in range(26)]
    for u, v, w, cnt in unique_tris:
        if u < 26:
            letter_tris[u].append((u, v, w, cnt))
        if v < 26 and v != u:
            letter_tris[v].append((u, v, w, cnt))
        if w < 26 and w != u and w != v:
            letter_tris[w].append((u, v, w, cnt))

    word_items = list(
        Counter(re.findall(rb"[a-z]+", ciphertext.lower().encode("ascii", "ignore"))).items()
    )
    bi_table = _BI_TABLE
    tri_table = _TRI_TABLE

    # Build a frequency-aligned starting key as Restart 0.
    cipher_by_freq = sorted(range(26), key=lambda i: alpha_counts[i], reverse=True)
    freq_seed_key = [0] * 27
    freq_seed_key[_SPACE_SYM] = _SPACE_SYM
    for c_sym, p_sym in zip(cipher_by_freq, _FREQ_ORDER_INDICES):
        freq_seed_key[c_sym] = p_sym

    rng = random.Random(42)
    n_restarts = 4
    n_steps = 3500
    t_start = 14.0
    t_end = 0.2
    decay = (t_end / t_start) ** (1.0 / n_steps)

    sa_candidates = {}
    for restart in range(n_restarts):
        if restart == 0:
            key = freq_seed_key[:]
        else:
            perm = list(range(26))
            rng.shuffle(perm)
            key = perm + [_SPACE_SYM]

        cur_score = 0.0
        for u, v, cnt in unique_bis:
            cur_score += bi_table[key[u] * 27 + key[v]] * cnt
        for u, v, w, cnt in unique_tris:
            cur_score += tri_table[(key[u] * 27 + key[v]) * 27 + key[w]] * cnt

        best_sa_key = key[:]
        best_sa_score = cur_score
        temp = t_start

        for _ in range(n_steps):
            a = rng.randrange(26)
            b = rng.randrange(25)
            if b >= a:
                b += 1

            delta = _swap_ngram_delta(
                a, b, key, letter_bis, letter_tris, bi_table, tri_table
            )
            if delta >= 0.0 or rng.random() < math.exp(delta / temp):
                key[a], key[b] = key[b], key[a]
                cur_score += delta
                if cur_score > best_sa_score:
                    best_sa_score = cur_score
                    best_sa_key = key[:]

            temp *= decay

        key_sig = tuple(best_sa_key)
        if key_sig not in sa_candidates or best_sa_score > sa_candidates[key_sig][1]:
            sa_candidates[key_sig] = (best_sa_key, best_sa_score)

    global_best_key = None
    global_best_total = float("-inf")
    for cand_key, cand_score in sa_candidates.values():
        polished_key, total_score = _polish_hill_climb(
            cand_key, letter_bis, letter_tris, bi_table, tri_table, word_items, cand_score
        )
        if total_score > global_best_total:
            global_best_total = total_score
            global_best_key = polished_key

    # Apply the winning key preserving original ASCII case and non-letters.
    lower_plain = "".join(_LOWER_ALPHA[global_best_key[i]] for i in range(26))
    upper_plain = lower_plain.upper()
    trans_table = str.maketrans(_LOWER_ALPHA + _LOWER_ALPHA.upper(), lower_plain + upper_plain)
    return ciphertext.translate(trans_table)
