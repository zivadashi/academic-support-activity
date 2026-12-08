# ==============================================================================
# SHARED CONSTANTS (Matches skeletons/decipher.py for plug-and-play testing)
# ==============================================================================
ENGLISH_FREQ = {
    "a": 0.08167, "b": 0.01492, "c": 0.02782, "d": 0.04253,
    "e": 0.12703, "f": 0.02228, "g": 0.02015, "h": 0.06094,
    "i": 0.06966, "j": 0.00153, "k": 0.00772, "l": 0.04025,
    "m": 0.02406, "n": 0.06749, "o": 0.07507, "p": 0.01929,
    "q": 0.00095, "r": 0.05987, "s": 0.06327, "t": 0.09057,
    "u": 0.02758, "v": 0.00978, "w": 0.02360, "x": 0.00150,
    "y": 0.01974, "z": 0.00074,
}

COMMON_WORDS = frozenset({
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "i",
    "it", "for", "not", "on", "with", "he", "as", "you", "do", "at",
    "this", "but", "his", "by", "from", "they", "we", "say", "her", "she",
    "or", "an", "will", "my", "one", "all", "would", "there", "their", "what",
    "so", "up", "out", "if", "about", "who", "get", "which", "go", "me",
    "when", "make", "can", "like", "time", "no", "just", "him", "know", "take",
    "people", "into", "year", "your", "good", "some", "could", "them", "see", "other",
    "than", "then", "now", "look", "only", "come", "its", "over", "think", "also",
    "back", "after", "use", "two", "how", "our", "work", "first", "well", "way",
    "even", "new", "want", "because", "any", "these", "give", "day", "most", "us",
    "is", "are", "was", "were", "been", "being", "has", "had", "did", "does",
    "am", "may", "might", "must", "shall", "should", "made", "said", "found", "used",
    "called", "known", "seen", "given", "taken", "built", "kept", "held", "left", "brought",
    "thought", "became", "began", "wrote", "read", "through", "long", "very", "much", "before",
    "where", "between", "both", "under", "while", "still", "each", "those", "every", "great",
    "world", "small", "large", "many", "such", "water", "light", "earth", "stone", "wood",
    "wind", "rain", "sun", "sea", "land", "river", "hill", "road", "city", "town",
    "house", "room", "door", "wall", "book", "word", "name", "line", "form", "part",
    "place", "life", "hand", "eye", "head", "voice", "sound", "air", "fire", "cold",
    "warm", "dark", "high", "low", "deep", "wide", "near", "far", "early", "old",
})

ENGLISH_REFERENCE_TEXT = (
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


# ==============================================================================
# LEVEL 1: Caesar Cipher
# ==============================================================================
def level_1_caesar(ciphertext):
    """
    Decrypts a Caesar cipher by scoring all 26 shifts with Chi-squared
    letter frequency analysis and choosing the minimum Chi-squared shift.

    Self-contained so it can be pasted directly into skeletons/decipher.py.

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

    total = len(letter_indices)
    if total == 0:
        return ciphertext

    counts = [0] * 26
    for idx in letter_indices:
        counts[idx] += 1

    freq_tuple = tuple(ENGLISH_FREQ[chr(97 + i)] for i in range(26))
    best_shift = 0
    best_chi2 = float("inf")
    for shift in range(26):
        chi2 = 0.0
        for p_idx in range(26):
            observed = counts[(p_idx + shift) % 26]
            expected = total * freq_tuple[p_idx]
            diff = observed - expected
            chi2 += (diff * diff) / expected
        if chi2 < best_chi2:
            best_chi2 = chi2
            best_shift = shift

    out = []
    for ch in ciphertext:
        code = ord(ch)
        if 65 <= code <= 90:
            out.append(chr(((code - 65 - best_shift) % 26) + 65))
        elif 97 <= code <= 122:
            out.append(chr(((code - 97 - best_shift) % 26) + 97))
        else:
            out.append(ch)
    return "".join(out)


# ==============================================================================
# LEVEL 2: Vigenere Cipher
# ==============================================================================
def level_2_vigenere(ciphertext):
    """
    Decrypts a Vigenere cipher with unknown keyword and length (2..12).
    Estimates key length via Index of Coincidence across candidate column
    splits (selecting the smallest period peaking near English IoC ~0.066 to
    avoid multiples such as 2L), then cracks each column independently using
    Chi-squared Caesar analysis. Keyword index advances only on ASCII letters.

    Self-contained so it can be pasted directly into skeletons/decipher.py.

    Args:
        ciphertext (str): Vigenere-encrypted ASCII text.

    Returns:
        str: The decrypted plaintext with original case and non-letters intact.
    """
    freq_tuple = tuple(ENGLISH_FREQ[chr(97 + i)] for i in range(26))

    def index_of_coincidence(column):
        col_n = len(column)
        if col_n < 2:
            return 0.0
        counts = [0] * 26
        for idx in column:
            counts[idx] += 1
        numerator = 0
        for c in counts:
            if c > 1:
                numerator += c * (c - 1)
        return numerator / (col_n * (col_n - 1))

    def find_caesar_shift(column):
        total = len(column)
        if total == 0:
            return 0
        counts = [0] * 26
        for idx in column:
            counts[idx] += 1
        best_shift = 0
        best_chi2 = float("inf")
        for shift in range(26):
            chi2 = 0.0
            for p_idx in range(26):
                observed = counts[(p_idx + shift) % 26]
                expected = total * freq_tuple[p_idx]
                diff = observed - expected
                chi2 += (diff * diff) / expected
            if chi2 < best_chi2:
                best_chi2 = chi2
                best_shift = shift
        return best_shift

    def apply_shifts(text, shifts):
        k_len = len(shifts)
        out = []
        alpha_pos = 0
        for ch in text:
            code = ord(ch)
            if 65 <= code <= 90:
                shift = shifts[alpha_pos % k_len]
                out.append(chr(((code - 65 - shift) % 26) + 65))
                alpha_pos += 1
            elif 97 <= code <= 122:
                shift = shifts[alpha_pos % k_len]
                out.append(chr(((code - 97 - shift) % 26) + 97))
                alpha_pos += 1
            else:
                out.append(ch)
        return "".join(out)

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
        return apply_shifts(ciphertext, [find_caesar_shift(letter_indices)])

    max_candidate_len = min(12, n // 2)
    ioc_by_len = {}
    for key_len in range(2, max_candidate_len + 1):
        col_iocs = [
            index_of_coincidence(letter_indices[offset::key_len])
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
        find_caesar_shift(letter_indices[offset::best_len])
        for offset in range(best_len)
    ]
    return apply_shifts(ciphertext, shifts)


# ==============================================================================
# LEVEL 3: Monoalphabetic Substitution Cipher
# ==============================================================================
def level_3_substitution(ciphertext):
    """
    Decrypts a monoalphabetic substitution cipher using deterministic seeded
    Simulated Annealing with random restarts and steepest-ascent polishing,
    optimizing a character-and-boundary bigram/trigram log-probability model
    combined with a common-word match bonus.

    Self-contained so it can be pasted directly into skeletons/decipher.py.

    Args:
        ciphertext (str): Monoalphabetic substitution-encrypted ASCII text.

    Returns:
        str: The decrypted plaintext with original case and non-letters intact.
    """
    from collections import Counter
    import math
    import random
    import re

    alphabet_size = 27  # 0..25 for 'a'..'z', 26 for collapsed word boundaries
    space_sym = 26
    lower_alpha = "abcdefghijklmnopqrstuvwxyz"
    lower_bytes = b"abcdefghijklmnopqrstuvwxyz"

    def encode_with_boundaries(text):
        seq = [space_sym]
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
                seq.append(space_sym)
                prev_space = True

        if not prev_space:
            seq.append(space_sym)
        return seq

    def build_model():
        cache = getattr(level_3_substitution, "_model_cache", None)
        cache_key = (id(ENGLISH_REFERENCE_TEXT), id(COMMON_WORDS), id(ENGLISH_FREQ))
        if cache is not None and cache[0] == cache_key:
            return cache[1]

        ref_seq = encode_with_boundaries(ENGLISH_REFERENCE_TEXT)
        bi_counts = [0] * (alphabet_size * alphabet_size)
        tri_counts = [0] * (alphabet_size * alphabet_size * alphabet_size)

        ref_n = len(ref_seq)
        for i in range(ref_n - 1):
            bi_counts[ref_seq[i] * alphabet_size + ref_seq[i + 1]] += 1
        for i in range(ref_n - 2):
            tri_counts[
                (ref_seq[i] * alphabet_size + ref_seq[i + 1]) * alphabet_size
                + ref_seq[i + 2]
            ] += 1

        bi_alpha = 0.1
        bi_denom = (ref_n - 1) + bi_alpha * (alphabet_size * alphabet_size)
        bi_table = [math.log((c + bi_alpha) / bi_denom) for c in bi_counts]

        tri_alpha = 0.05
        tri_denom = (ref_n - 2) + tri_alpha * (
            alphabet_size * alphabet_size * alphabet_size
        )
        tri_table = [math.log((c + tri_alpha) / tri_denom) for c in tri_counts]

        freq_order = sorted(
            range(26), key=lambda i: ENGLISH_FREQ[chr(97 + i)], reverse=True
        )
        common_bytes = frozenset(w.lower().encode("ascii") for w in COMMON_WORDS)
        all_pairs = tuple((a, b) for a in range(26) for b in range(a + 1, 26))

        model = (bi_table, tri_table, freq_order, common_bytes, all_pairs)
        level_3_substitution._model_cache = (cache_key, model)
        return model

    def swap_ngram_delta(a, b, key, letter_bis, letter_tris, bi_table, tri_table):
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

    def score_word_bonus(key, word_items, common_bytes):
        trans = bytes.maketrans(lower_bytes, bytes(97 + key[i] for i in range(26)))
        bonus = 0.0
        for cword, cnt in word_items:
            pword = cword.translate(trans)
            if pword in common_bytes:
                wlen = len(pword)
                weight = 1.5 if wlen == 1 else (3.5 * wlen)
                bonus += weight * cnt
        return bonus

    def polish_hill_climb(
        key, letter_bis, letter_tris, bi_table, tri_table, word_items, common_bytes, all_pairs, base_ngram
    ):
        cur_ngram = base_ngram
        cur_word = score_word_bonus(key, word_items, common_bytes)
        cur_total = cur_ngram + cur_word

        while True:
            best_delta_total = 1e-9
            best_pair = None
            best_ngram = cur_ngram
            best_word = cur_word

            for a, b in all_pairs:
                delta_ng = swap_ngram_delta(
                    a, b, key, letter_bis, letter_tris, bi_table, tri_table
                )
                key[a], key[b] = key[b], key[a]
                new_word = score_word_bonus(key, word_items, common_bytes)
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

    seq = encode_with_boundaries(ciphertext)
    alpha_counts = [0] * 26
    has_alpha = False
    for sym in seq:
        if sym < 26:
            alpha_counts[sym] += 1
            has_alpha = True

    if not has_alpha:
        return ciphertext

    bi_table, tri_table, freq_order, common_bytes, all_pairs = build_model()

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

    # Build a frequency-aligned starting key as Restart 0.
    cipher_by_freq = sorted(range(26), key=lambda i: alpha_counts[i], reverse=True)
    freq_seed_key = [0] * 27
    freq_seed_key[space_sym] = space_sym
    for c_sym, p_sym in zip(cipher_by_freq, freq_order):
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
            key = perm + [space_sym]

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

            delta = swap_ngram_delta(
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
        polished_key, total_score = polish_hill_climb(
            cand_key,
            letter_bis,
            letter_tris,
            bi_table,
            tri_table,
            word_items,
            common_bytes,
            all_pairs,
            cand_score,
        )
        if total_score > global_best_total:
            global_best_total = total_score
            global_best_key = polished_key

    # Apply the winning key preserving original ASCII case and non-letters.
    lower_plain = "".join(lower_alpha[global_best_key[i]] for i in range(26))
    upper_plain = lower_plain.upper()
    trans_table = str.maketrans(lower_alpha + lower_alpha.upper(), lower_plain + upper_plain)
    return ciphertext.translate(trans_table)
