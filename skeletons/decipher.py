import base64
import random
import time

# NOTE: Use ONLY the Python standard library (no external packages).

# Change this to 1, 2, or 3 to test different levels
CURRENT_LEVEL = 1

# Standard English unigram letter probabilities (a-z), summing to ~1.0
ENGLISH_FREQ = {
    "a": 0.08167, "b": 0.01492, "c": 0.02782, "d": 0.04253,
    "e": 0.12703, "f": 0.02228, "g": 0.02015, "h": 0.06094,
    "i": 0.06966, "j": 0.00153, "k": 0.00772, "l": 0.04025,
    "m": 0.02406, "n": 0.06749, "o": 0.07507, "p": 0.01929,
    "q": 0.00095, "r": 0.05987, "s": 0.06327, "t": 0.09057,
    "u": 0.02758, "v": 0.00978, "w": 0.02360, "x": 0.00150,
    "y": 0.01974, "z": 0.00074,
}

# 200 common lowercase English words for scoring candidate plaintexts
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

# General English reference passage (~6,770 chars) for training n-gram models.
# Completely distinct from all secret test plaintexts below.
ENGLISH_REFERENCE_TEXT = (
    "Across medieval Europe, the rhythm of daily life in market towns was anchored by the "
    "steady tolling of bronze bells mounted inside stone towers. Before mechanical escapements "
    "became reliable, civic watchmen measured daylight using water clocks, sundials, and "
    "marked tallow candles that burned at predictable rates. Once iron gear trains and "
    "weighted verge mechanisms spread from monastery courtyards to public squares, a single "
    "clockmaker could regulate the working hours of bakers, weavers, masons, and merchants "
    "alike. People adjusted their meetings to chime intervals rather than vague estimations "
    "of the afternoon sun, and pride in civic timekeeping grew so strong that rival cities "
    "commissioned elaborate astronomical dials showing moon phases alongside the hours.\n\n"
    "Parallel to the rise of public clocks, the craft of making durable rag paper transformed "
    "how scholars and clerks preserved everyday knowledge. Linen scraps collected by peddlers "
    "were soaked in wooden vats, beaten with water-powered trip hammers into fine pulp, and "
    "lifted onto wire molds to dry into crisp sheets. Bookbinders folded those sheets into "
    "quires, stitched them onto raised hemp cords, and encased the spines in oak boards "
    "covered with tanned calfskin. In quiet reading rooms, librarians cataloged ledgers, "
    "botanical drawings, travel diaries, and legal charters on tall pine shelves, ensuring "
    "that practical observations survived long after their authors had passed away.\n\n"
    "Along rocky coastlines where winter fog rolled swiftly across shipping lanes, harbor "
    "pilots depended on tall masonry lighthouses to guide timber vessels safely past hidden "
    "reefs. Keepers climbed spiral staircases each dusk to trim cotton wicks, polish curved "
    "brass reflectors, and wind heavy clockwork weights that rotated colored glass panels "
    "every few seconds. Different flash intervals allowed experienced captains to distinguish "
    "one headland from another even during heavy squalls. When storms battered outer breakwaters, "
    "lookouts also hoisted canvas signal flags or fired warning flares so coastal crews could "
    "prepare spare hawsers, lanterns, and sturdy lifeboats before high tide arrived.\n\n"
    "In growing river cities, planners eventually recognized that crowded workshops and narrow "
    "alleys needed open green spaces where families could breathe fresh air on Sunday "
    "afternoons. Landscape designers laid out curving gravel paths beneath elm and maple "
    "trees, carved granite basins for tiered fountains, and built wooden bandstands for "
    "evening concerts. Children sailed small cedar boats across shallow reflecting ponds while "
    "older neighbors played quiet games of chess on stone benches nearby. Throughout spring "
    "and autumn, gardeners tended beds of lavender, tulips, and ornamental grasses, turning "
    "former industrial lots into welcoming civic commons shared by every quarter of town.\n\n"
    "Before steel rails linked distant provinces, overland communication relied on relay "
    "stations spaced roughly fifteen miles apart along rutted post roads. Riders and coach "
    "drivers exchanged leather mail pouches at roadside inns while ostlers harnessed fresh "
    "teams of horses in under five minutes. Later, strung copper wires carried short and long "
    "electrical pulses from wooden telegraph poles straight into brick station offices, "
    "shrinking week-long journeys for urgent dispatches into mere moments. Clerks learned to "
    "read clicking brass sounders by ear, translating dots and dashes onto yellow paper slips "
    "for newspapers, grain brokers, and worried relatives waiting near the depot counter.\n\n"
    "Inside rural pottery sheds, generations of artisans shaped wet river clay on kick wheels "
    "spun steadily by foot power. Once pitchers, bowls, and storage crocks dried to a firm "
    "leather state, potters dipped them into buckets of crushed feldspar, wood ash, and quartz "
    "suspended in water. Loading a domed brick kiln required careful stacking with refractory "
    "shelves so hot flames could circulate evenly from firebox to chimney flue. Over two full "
    "days of stoking split oak logs, intense heat fused mineral glazes into smooth, waterproof "
    "surfaces colored deep cobalt blue, warm amber, or speckled celadon green.\n\n"
    "Engineering inland trade routes also demanded sturdy stone bridges and stepped canal locks "
    "capable of carrying loaded barges over gentle hills. Surveyors drove wooden stakes across "
    "meadows to mark level contours, while quarrymen wedged blocks of limestone into tight "
    "arches set over timber centering frames. At each canal lock, heavy oak miter gates held "
    "back tons of water until sluice paddles opened to raise or lower wooden boats between "
    "upper and lower reaches. Mule teams walked smoothly along cobbled towpaths beside the "
    "waterway, pulling tons of coal, timber, wool, and salted provisions with remarkable ease.\n\n"
    "Meanwhile, curious naturalists kept neat leather notebooks filled with daily readings "
    "from mercury barometers, brass thermometers, and copper rain gauges mounted in backyard "
    "gardens. By comparing shifting wind directions against high cirrus streaks or low anvil "
    "thunderheads, patient observers noticed recurring patterns ahead of cold fronts and warm "
    "spells. They recorded the exact dates when swallows returned to barn rafters, when frost "
    "first silvered meadow grass, and how sudden pressure drops preceded autumn gales. Those "
    "humble parish journals eventually supplied early meteorologists with decades of trustworthy "
    "evidence for mapping regional climate habits across entire continents.\n\n"
    "Down narrow side streets near river docks, weavers worked rhythmic wooden treadle looms "
    "from dawn until late twilight, throwing shuttles wound with linen, wool, or combed cotton "
    "yarn across tightly stretched warp threads. Before bolts of cloth reached tailoring shops, "
    "dyers simmered roots, bark, indigo leaves, and crushed madder inside copper cauldrons "
    "mordanted with alum crystals to lock vivid colors against sun and frequent washing. "
    "Inspectors examined each finished bolt under north-facing windows, counting thread density "
    "through small brass magnifying glasses and stamping wax seals onto approved hems so distant "
    "buyers could trust the weight and weave without unrolling every bundle.\n\n"
    "At weekly country fairs held around cobblestone squares, fair trade depended on standardized "
    "brass weights and seasoned oak measuring rods locked inside the town hall vault between "
    "market days. Farmers arranged wicker baskets of crisp onions, salted butter crocks, dried "
    "beans, and jars of wildflower honey beneath canvas awnings while coopers tapped tight "
    "iron hoops around seasoned ash barrels. Merchants settled accounts in notched tally sticks "
    "or worn silver coins tested on smooth black touchstones, shaking hands over agreed prices "
    "as fiddle music drifted from nearby taverns and wagons rolled homeward along quiet lanes."
)


# ==============================================================================
# LEVEL 1: Caesar Cipher (Shift Cipher)
# ==============================================================================
def level_1_caesar(ciphertext):
    """
    Level 1: The input is an English message encrypted with a Caesar cipher,
    which shifts each ASCII letter forward by a fixed secret integer (1-25).

    Rules:
        - Only ASCII letters (a-z, A-Z) were encrypted, preserving original
          letter case (A-Z stays uppercase, a-z stays lowercase).
        - Spaces, newlines, digits, and punctuation are left untouched.

    Goal:
        Automatically recover the exact plaintext (100.0% accuracy across all
        test cases) without knowing the secret shift, e.g. by comparing the
        letter distribution of each candidate shift against ENGLISH_FREQ.

    Args:
        ciphertext: A Caesar-encrypted string.

    Returns:
        str: The deciphered English plaintext.
    """
    # ==========================================
    # write your level 1 code here
    # ==========================================

    # Placeholder: return ciphertext unmodified
    return ciphertext


# ==============================================================================
# LEVEL 2: Vigenere Cipher (Polyalphabetic Substitution)
# ==============================================================================
def level_2_vigenere(ciphertext):
    """
    Level 2: The input is an English message encrypted with a Vigenere cipher
    using an unknown secret keyword (5-7 letters long).

    Rules:
        - Only ASCII letters (a-z, A-Z) were encrypted, preserving original
          letter case (A-Z stays uppercase, a-z stays lowercase).
        - Spaces, newlines, digits, and punctuation are left untouched.
        - The keyword index advances ONLY on alphabetic characters (non-letter
          characters do not consume or advance the key position).

    Goal:
        Automatically recover the exact plaintext (100.0% accuracy across all
        test cases within the 5.0s total time limit) without knowing the
        keyword or its length, e.g. by estimating key length via Index of
        Coincidence (IoC) and cracking each column independently.

    Args:
        ciphertext: A Vigenere-encrypted string.

    Returns:
        str: The deciphered English plaintext.
    """
    # ==========================================
    # write your level 2 code here
    # ==========================================

    # Placeholder: return ciphertext unmodified
    return ciphertext


# ==============================================================================
# LEVEL 3: Monoalphabetic Substitution Cipher
# ==============================================================================
def level_3_substitution(ciphertext):
    """
    Level 3: The input is an English message encrypted with an arbitrary
    monoalphabetic substitution cipher (a secret permutation of the 26
    letters, giving 26! possible keys).

    Rules:
        - Only ASCII letters (a-z, A-Z) were encrypted, preserving original
          letter case (A-Z stays uppercase, a-z stays lowercase).
        - Spaces, newlines, digits, and punctuation are left untouched.

    Goal:
        Automatically recover the plaintext with >= 98.0% character accuracy
        on every test case within the 10.0s total time limit, e.g. by using
        hill climbing / simulated annealing with n-gram log-probabilities
        trained on ENGLISH_REFERENCE_TEXT and word matches from COMMON_WORDS.

    Args:
        ciphertext: A substitution-encrypted string.

    Returns:
        str: The deciphered English plaintext.
    """
    # ==========================================
    # write your level 3 code here
    # ==========================================

    # Placeholder: return ciphertext unmodified
    return ciphertext


# ==============================================================================
# SIMULATION TESTERS (Pre-implemented)
# ==============================================================================
# Please do not peek at or hardcode against the encoded test plaintexts below;
# your decipherer should work on any unseen English text!

_LEVEL_1_TESTS_B64 = [
    (
        "QXQgNjo0NSBldmVyeSB3ZWVrZGF5IG1vcm5pbmcsIHRoZSBjb21tdXRlciB0cmFpbiBwdWxscyBvbnRvIHBs"
        "YXRmb3JtIGZvdXIgcmlnaHQgYXMgc3RlYW0gcmlzZXMgZnJvbSBjb2ZmZWUga2lvc2tzIGFsb25nIHRoZSBj"
        "b25jb3Vyc2UuIFBhc3NlbmdlcnMgZm9sZCBkYW1wIHVtYnJlbGxhcywgc2NhbiByb3V0ZSBib2FyZHMsIGFu"
        "ZCBjbGFpbSBjb3JuZXIgc2VhdHMgYmVzaWRlIGZvZ2dlZCB3aW5kb3dzIGJlZm9yZSB0aGUgd2hpc3RsZSBz"
        "b3VuZHMuIFdpdGhpbiB0ZW4gbWludXRlcyB0aGUgY2l0eSBza3lsaW5lIGdpdmVzIHdheSB0byBxdWlldCBi"
        "cmljayBzdWJ1cmJzLCB3ZXQgcmFpbHJvYWQgdGllcywgYW5kIGJyaWdodCB5ZWxsb3cgc3RhdGlvbiBzaWdu"
        "cyBmbGFzaGluZyBwYXN0IGluIHN0ZWFkeSByaHl0aG0u"
    ),
    (
        "QmFraW5nIGNydXN0eSBzb3VyZG91Z2ggYnJlYWQgcmVxdWlyZXMgZmFyIG1vcmUgcGF0aWVuY2UgdGhhbiBm"
        "YW5jeSBraXRjaGVuIHRvb2xzLiBTdGFydCBieSBtaXhpbmcgc3RvbmUtZ3JvdW5kIHdoZWF0IGZsb3VyLCBj"
        "b29sIHdhdGVyLCBhbmQgYSBzcG9vbmZ1bCBvZiBsaXZlbHkgc3RhcnRlciB1bnRpbCBubyBkcnkgcG9ja2V0"
        "cyByZW1haW4uIEFmdGVyIGZvdXIgZ2VudGxlIGZvbGRzIHNwYWNlZCB0aGlydHkgbWludXRlcyBhcGFydCwg"
        "Y2hpbGwgdGhlIHNoYXBlZCBkb3VnaCBvdmVybmlnaHQgaW5zaWRlIGEgZmxvdXJlZCBiYXNrZXQuIEluIHRo"
        "ZSBtb3JuaW5nLCBzbGFzaCB0aGUgY29sZCBsb2FmIGNsZWFubHkgYW5kIGJha2UgaW5zaWRlIGEgcm9hcmlu"
        "ZyBEdXRjaCBvdmVuIHVudGlsIGdvbGRlbiBicm93bi4="
    ),
    (
        "SGVhbHRoeSBjb3JhbCByZWVmcyBzaGVsdGVyIGFuIGFzdG9uaXNoaW5nIHZhcmlldHkgb2YgbWFyaW5lIGxp"
        "ZmUgd2l0aGluIHN1cnByaXNpbmdseSBjbGVhciwgbnV0cmllbnQtcG9vciB0cm9waWNhbCB3YXRlcnMuIFRp"
        "bnkgcG9seXBzIGJ1aWxkIGxpbWVzdG9uZSBza2VsZXRvbnMgbGF5ZXIgYnkgbGF5ZXIsIGZvcm1pbmcgc2hl"
        "bHRlcmVkIGNyZXZpY2VzIHdoZXJlIHBhcnJvdGZpc2gsIGNsZWFuZXIgd3Jhc3NlcywgYW5kIHNwaW55IGxv"
        "YnN0ZXJzIGhpZGUgZnJvbSBsYXJnZXIgcHJlZGF0b3JzLiBBdCBkdXNrLCBzaGltbWVyaW5nIHNjaG9vbHMg"
        "b2Ygc2lsdmVyIG1pbm5vd3MgZHJpZnQgb3ZlciBmYW4gY29yYWxzIHdoaWxlIHNlYSB0dXJ0bGVzIGdsaWRl"
        "IGVmZm9ydGxlc3NseSBhYm92ZSBzYW5keSBjaGFubmVscyBuZWFyIHRoZSBkcm9wLW9mZi4="
    ),
    (
        "SGlnaCBtb3VudGFpbiBwYXNzZXMgY3JlYXRlIHRoZWlyIG93biB1bnByZWRpY3RhYmxlIHdlYXRoZXIgd2l0"
        "aGluIGEgc2luZ2xlIGFmdGVybm9vbi4gQ2xlYXIgYmx1ZSBza2llcyBhdCBkYXduIG9mdGVuIHlpZWxkIHRv"
        "IHRvd2VyaW5nIGN1bXVsdXMgY2xvdWRzIGJ5IG5vb24gYXMgd2FybSB2YWxsZXkgYWlyIHJpc2VzIHJhcGlk"
        "bHkgdXAgZ3Jhbml0ZSBzbG9wZXMuIEV4cGVyaWVuY2VkIGhpa2VycyBwYWNrIHdvb2wgbGF5ZXJzLCB3aW5k"
        "cHJvb2Ygc2hlbGxzLCBhbmQgZXh0cmEgd2F0ZXIgZXZlbiBpbiBKdWx5LCB3YXRjaGluZyBjbG9zZWx5IGZv"
        "ciBkaXN0YW50IHRodW5kZXJoZWFkcyBvciBzdWRkZW4gZ3VzdHMgdGhhdCBzaWduYWwgYSBjb2xkIHNxdWFs"
        "bCBzd2VlcGluZyBhY3Jvc3MgdGhlIGV4cG9zZWQgcmlkZ2Uu"
    ),
    (
        "QSBjb25jZXJ0IHZpb2xpbiBvd2VzIGl0cyB3YXJtIHZvaWNlIHRvIGNhcmVmdWwgd29vZCBzZWxlY3Rpb24g"
        "YW5kIHBhdGllbnQgaGFuZCBjYXJ2aW5nIHJhdGhlciB0aGFuIGFueSBzZWNyZXQgdmFybmlzaCByZWNpcGUu"
        "IEx1dGhpZXJzIHBhaXIgdGlnaHQtZ3JhaW5lZCBhbHBpbmUgc3BydWNlIGZvciB0aGUgcmVzb25hbnQgdG9w"
        "IHBsYXRlIHdpdGggY3VybHkgbWFwbGUgZm9yIHRoZSBhcmNoZWQgYmFjayBhbmQgcmlicy4gVXNpbmcgdGlu"
        "eSB0aHVtYiBwbGFuZXMgYW5kIHN0ZWVsIHNjcmFwZXJzLCB0aGV5IHR1bmUgdGhlIHdvb2RlbiB0aGlja25l"
        "c3MgdW50aWwgdGFwcGluZyB0aGUgYnJpZGdlIHByb2R1Y2VzIGEgY2xlYXIsIHJpbmdpbmcgbm90ZSB0aGF0"
        "IHByb2plY3RzIGFjcm9zcyBhbiBlbnRpcmUgYXVkaXRvcml1bS4="
    ),
]

_LEVEL_2_KEYS_B64 = [
    "T1JCSVQ=",
    "Q0lQSEVS",
    "Sk9VUk5FWQ==",
]

_LEVEL_2_TESTS_B64 = [
    (
        "TG9uZyBiZWZvcmUgb3JiaXRpbmcgc2F0ZWxsaXRlcyBtYXBwZWQgZXZlcnkgY29hc3RsaW5lIHRvIHRoZSBu"
        "ZWFyZXN0IG1ldGVyLCBvY2VhbiBjYXJ0b2dyYXBoZXJzIHBpZWNlZCB0b2dldGhlciB0aGUgc2hhcGUgb2Yg"
        "Y29udGluZW50cyBmcm9tIHdlYXRoZXJlZCBzaGlwIGxvZ3MgYW5kIGJyYXNzIHNleHRhbnQgcmVhZGluZ3Mu"
        "IER1cmluZyBzaXh0ZWVudGgtY2VudHVyeSB2b3lhZ2VzLCBuYXZpZ2F0b3JzIG1lYXN1cmVkIGxhdGl0dWRl"
        "IGJ5IHNpZ2h0aW5nIHRoZSBtaWRkYXkgc3VuIG9yIHRoZSBOb3J0aCBTdGFyIGFib3ZlIHRoZSBob3Jpem9u"
        "LCB5ZXQgZGV0ZXJtaW5pbmcgZWFzdC13ZXN0IGxvbmdpdHVkZSByZW1haW5lZCBhbiBlbHVzaXZlIHB1enps"
        "ZSBmb3IgZ2VuZXJhdGlvbnMuIFNhaWxvcnMgdG9zc2VkIHdvb2RlbiBjaGlwIGxvZ3MgdGllZCB0byBrbm90"
        "dGVkIHJvcGVzIG92ZXIgdGhlIHN0ZXJuIHRvIGVzdGltYXRlIHZlc3NlbCBzcGVlZCB0aHJvdWdoIGNob3Bw"
        "eSBjdXJyZW50cywgY291bnRpbmcgc2FuZGdsYXNzIHNlY29uZHMgd2hpbGUgbWFnbmV0aWMgY29tcGFzcyBu"
        "ZWVkbGVzIHRyZW1ibGVkIGluc2lkZSB3b29kZW4gYmlubmFjbGVzLgoKQmVjYXVzZSB0aW55IGVycm9ycyBp"
        "biBlc3RpbWF0ZWQgZHJpZnQgY29tcG91bmRlZCBvdmVyIHdlZWtzIGF0IHNlYSwgaXNsYW5kcyBmcmVxdWVu"
        "dGx5IGFwcGVhcmVkIG9uIG5hdXRpY2FsIGNoYXJ0cyBkb3plbnMgb2YgbWlsZXMgZnJvbSB0aGVpciB0cnVl"
        "IHBvc2l0aW9ucy4gSHlkcm9ncmFwaGljIGV4cGVkaXRpb25zIGV2ZW50dWFsbHkgY2FycmllZCB0d2luIG1h"
        "cmluZSBjaHJvbm9tZXRlcnMgY3VzaGlvbmVkIGluIGdpbWJhbGVkIG1haG9nYW55IGJveGVzIHNvIGFzdHJv"
        "bm9tZXJzIGNvdWxkIGNvbXBhcmUgbG9jYWwgbm9vbiBhZ2FpbnN0IHJlZmVyZW5jZSB0aW1lIGF0IGhvbWUg"
        "cG9ydC4gRHJhZnRzbWVuIGJhY2sgb24gc2hvcmUgZW5ncmF2ZWQgY29wcGVyIHByaW50aW5nIHBsYXRlcyB3"
        "aXRoIGZpbmUgaGFjaHVyZSBsaW5lcyBzaG93aW5nIGNvYXN0YWwgY2xpZmZzLCBzaGFsbG93IHNhbmRiYXJz"
        "LCBhbmQgcHJldmFpbGluZyB0cmFkZSB3aW5kcy4gV2hlbiBmcmVzaCBzaGVldHMgcm9sbGVkIG9mZiBoZWF2"
        "eSB3b29kZW4gcHJlc3Nlcywgc2VhIGNhcHRhaW5zIGFubm90YXRlZCB0aGUgbWFyZ2lucyBpbiB3YXRlcnBy"
        "b29mIGluayB3aXRoIHVwZGF0ZWQgZGVwdGggc291bmRpbmdzLCBmcmVzaHdhdGVyIHNwcmluZ3MsIGFuZCBz"
        "YWZlIGFuY2hvcmFnZXMgZGlzY292ZXJlZCBkdXJpbmcgc3Rvcm15IHdpbnRlciBjcm9zc2luZ3MgYXJvdW5k"
        "IHRyZWFjaGVyb3VzIHJvY2t5IGNhcGVzLg=="
    ),
    (
        "QmVuZWF0aCB0aGUgc2hhZGVkIGZsb29yIG9mIGFuIG9sZC1ncm93dGggdGVtcGVyYXRlIGZvcmVzdCBsaWVz"
        "IGEgaGlkZGVuIGJpb2xvZ2ljYWwgZXhjaGFuZ2UgbmV0d29yayBhbG1vc3QgaW52aXNpYmxlIHRvIGNhc3Vh"
        "bCB3YWxrZXJzIGFib3ZlIGdyb3VuZC4gVGhyZWFkbGlrZSBmdW5nYWwgZmlsYW1lbnRzIGtub3duIGFzIG15"
        "Y2VsaXVtIHdlYXZlIHRpZ2h0bHkgYXJvdW5kIHRoZSBmaW5lIHJvb3QgdGlwcyBvZiBmaXJzLCBtYXBsZXMs"
        "IGFuZCBhbmNpZW50IG9ha3MsIGV4dGVuZGluZyB0aGVpciByZWFjaCBpbnRvIG1pY3Jvc2NvcGljIHBvcmVz"
        "IG9mIGRhbXAgbWluZXJhbCBzb2lsLiBJbiBleGNoYW5nZSBmb3Igc2ltcGxlIHN1Z2FycyBwcm9kdWNlZCBo"
        "aWdoIGluIHN1bmxpdCBsZWFmIGNhbm9waWVzLCB0aGVzZSBzeW1iaW90aWMgZnVuZ2kgZ2F0aGVyIHNjYXJj"
        "ZSBwaG9zcGhvcnVzLCBuaXRyb2dlbiwgYW5kIHRyYWNlIG1vaXN0dXJlIHRoYXQgd29vZHkgcm9vdHMgYWxv"
        "bmUgc3RydWdnbGUgdG8gYWJzb3JiIGZyb20gY29tcGFjdGVkIGVhcnRoLgoKRm9yZXN0IGVjb2xvZ2lzdHMg"
        "c3R1ZHlpbmcgZmFsbGVuIGxvZ3MgYW5kIHJpY2ggbGVhZiBsaXR0ZXIgZGlzY292ZXJlZCB0aGF0IG1hdHVy"
        "ZSB0cmVlcyBmcmVxdWVudGx5IHNoYXJlIGNhcmJvbiBjb21wb3VuZHMgdGhyb3VnaCB0aGVzZSBzaGFyZWQg"
        "dW5kZXJncm91bmQgYnJpZGdlcyB3aXRoIHNoYWRlZCBzZWVkbGluZ3Mgc3RydWdnbGluZyBiZW5lYXRoIHRo"
        "aWNrIGZlcm5zLiBXaGVuIGF1dHVtbiBzdG9ybXMgdG9wcGxlIGFuIGFnaW5nIGNlZGFyLCBzYXByb3BoeXRp"
        "YyBkZWNvbXBvc2VycyBpbW1lZGlhdGVseSBjb2xvbml6ZSB0aGUgaGVhcnR3b29kLCBicmVha2luZyB0b3Vn"
        "aCBjZWxsdWxvc2UgZmliZXJzIGludG8gc3Bvbmd5IG51cnNlIGxvZ3Mgd2hlcmUgbW9zcywgaGVtbG9jayBz"
        "YXBsaW5ncywgYW5kIHNhbGFtYW5kZXJzIHRocml2ZS4gRXZlbiB0aW55IHNwcmluZ3RhaWxzLCBlYXJ0aHdv"
        "cm1zLCBhbmQgYnVycm93aW5nIGJlZXRsZXMgcGxheSBlc3NlbnRpYWwgc3VwcG9ydGluZyByb2xlcyBieSBz"
        "aHJlZGRpbmcgZHJ5IHBpbmUgbmVlZGxlcyBhbmQgYWVyYXRpbmcgdXBwZXIgdG9wc29pbCBsYXllcnMuIFdp"
        "dGhvdXQgdGhhdCBidXN0bGluZyBzdWJ0ZXJyYW5lYW4gcGFydG5lcnNoaXAgcmVjeWNsaW5nIG51dHJpZW50"
        "cyBzZWFzb24gYWZ0ZXIgc2Vhc29uLCB0b3dlcmluZyB3b29kbGFuZCBjYXRoZWRyYWxzIHdvdWxkIHF1aWNr"
        "bHkgZXhoYXVzdCB0aGUgc2hhbGxvdyByZXNlcnZlcyBsb2NrZWQgaW5zaWRlIHJvY2t5IG1vdW50YWluIHNs"
        "b3Blcy4="
    ),
    (
        "SW4gdGhlIGVhcmxpZXN0IGRlY2FkZXMgb2YgbW90aW9uIHBpY3R1cmVzLCBuZWlnaGJvcmhvb2QgdGhlYXRl"
        "cnMgb2ZmZXJlZCBmYXIgbW9yZSB0aGFuIGZsaWNrZXJpbmcgYmxhY2stYW5kLXdoaXRlIGltYWdlcyBwcm9q"
        "ZWN0ZWQgb250byBzdHJldGNoZWQgbGluZW4gc2NyZWVucy4gQmVoaW5kIHZlbHZldCBjdXJ0YWlucyBvciBp"
        "bnNpZGUgc3Vua2VuIG9yY2hlc3RyYSBwaXRzLCBza2lsbGVkIHBpYW5pc3RzIGFuZCB0aGVhdGVyIG9yZ2Fu"
        "aXN0cyB3YXRjaGVkIGV2ZXJ5IGdlc3R1cmUgb24gc2NyZWVuIHNvIHRoZWlyIGltcHJvdmlzZWQgY2hvcmRz"
        "IGNvdWxkIG1hdGNoIGdhbGxvcGluZyBjaGFzZXMsIHF1aWV0IHJvbWFuY2UsIG9yIHN1ZGRlbiBjb21lZGlj"
        "IG1pc2hhcHMuIFN0dWRpb3MgZGlzdHJpYnV0ZWQgdGhpY2sgY3VlIHNoZWV0cyBzdWdnZXN0aW5nIGNsYXNz"
        "aWNhbCBvdmVydHVyZXMgYW5kIGZvbGsgbWVsb2RpZXMgdGltZWQgdG8gc3BlY2lmaWMgdGl0bGUgY2FyZHMs"
        "IHlldCBnaWZ0ZWQgaG91c2UgbXVzaWNpYW5zIHJvdXRpbmVseSB3b3ZlIHRvZ2V0aGVyIHNlYW1sZXNzIGxp"
        "dmUgc2NvcmVzIHdpdGhvdXQgZ2xhbmNpbmcgZG93biBhdCBzaGVldCBtdXNpYy4KClByZXNlcnZpbmcgdGhv"
        "c2UgZnJhZ2lsZSBuaXRyYXRlIHJlZWxzIHByb3ZlZCBmYXIgaGFyZGVyIHRoYW4gZmlsbWluZyB0aGVtIHVu"
        "ZGVyIGJyaWdodCBnbGFzcy1yb29mZWQgc3R1ZGlvIHN0YWdlcy4gQ2VsbHVsb3NlIG5pdHJhdGUgZmlsbSBw"
        "cm9kdWNlZCBsdW1pbm91cyBzaWx2ZXIgdG9uZXMgYW5kIHNoYXJwIGNvbnRyYXN0LCBidXQgY2hlbWljYWwg"
        "aW5zdGFiaWxpdHkgbWVhbnQgcG9vcmx5IHN0b3JlZCBjYW5pc3RlcnMgc2xvd2x5IGdyZXcgYnJpdHRsZSwg"
        "d2FycGVkLCBvciBpZ25pdGVkIHNwb250YW5lb3VzbHkgaW5zaWRlIGhvdCBwcm9qZWN0aW9uIGJvb3Rocy4g"
        "TW9kZXJuIGZpbG0gYXJjaGl2aXN0cyBub3cgc3BlbmQgcGF0aWVudCBtb250aHMgaW5zcGVjdGluZyBzaHJ1"
        "bmtlbiBwZXJmb3JhdGlvbnMgZnJhbWUgYnkgZnJhbWUgb24gaGFuZC1jcmFua2VkIHJld2luZGVycyBpbnNp"
        "ZGUgY2xpbWF0ZS1jb250cm9sbGVkIHZhdWx0cy4gV2hlbmV2ZXIgYSBtaXNzaW5nIHJlZWwgdHVybnMgdXAg"
        "aW5zaWRlIGEgZm9yZ290dGVuIGF0dGljIHRydW5rIG9yIHNtYWxsLXRvd24gdGhlYXRlciBiYXNlbWVudCwg"
        "c3BlY2lhbGlzdHMgY2FyZWZ1bGx5IGNsZWFuIGF3YXkgZHVzdCwgcmVwYWlyIHRvcm4gc3BsaWNlcyB3aXRo"
        "IGFyY2hpdmFsIHRhcGUsIGFuZCBzY2FuIGVhY2ggc3Vydml2aW5nIGZyYW1lIGRpZ2l0YWxseSBzbyBuZXcg"
        "YXVkaWVuY2VzIGNhbiBleHBlcmllbmNlIHNpbGVudCBzdG9yeXRlbGxpbmcgYXMgdml2aWRseSBhcyBzcGVj"
        "dGF0b3JzIGRpZCBhIGNlbnR1cnkgYWdvLg=="
    ),
]

_LEVEL_3_TESTS_B64 = [
    (
        "Um9tYW4gY2l2aWwgZW5naW5lZXJzIGVhcm5lZCBsYXN0aW5nIGZhbWUgbm90IG1lcmVseSBmb3IgbW9udW1l"
        "bnRhbCBhcmVuYXMgYW5kIHBhdmVkIGhpZ2h3YXlzLCBidXQgZm9yIGdyYXZpdHktZmVkIGFxdWVkdWN0cyB0"
        "aGF0IGRlbGl2ZXJlZCBjbGVhbiBtb3VudGFpbiBzcHJpbmcgd2F0ZXIgYWNyb3NzIGRvemVucyBvZiBtaWxl"
        "cyBvZiB1bmV2ZW4gY291bnRyeXNpZGUuIEJlZm9yZSBsYXlpbmcgYSBzaW5nbGUgc3RvbmUgYmxvY2ssIHN1"
        "cnZleSB0ZWFtcyBzaWdodGVkIGdlbnRsZSBkb3duaGlsbCBncmFkaWVudHMgdXNpbmcgYSB3ZWlnaHRlZCB3"
        "b29kZW4gZnJhbWUgY2FsbGVkIGEgY2hvcm9iYXRlcywgY2hlY2tpbmcgdGhhdCBjaGFubmVscyBkcm9wcGVk"
        "IG9ubHkgYSBmZXcgaW5jaGVzIGV2ZXJ5IGh1bmRyZWQgeWFyZHMuIFRvbyBzdGVlcCBhIHNsb3BlIHdvdWxk"
        "IHNjb3VyIG1hc29ucnkgam9pbnRzIGFuZCBidXJzdCBzZXR0bGluZyB0YW5rcywgd2hlcmVhcyB0b28gZmxh"
        "dCBhIGJlZCBpbnZpdGVkIHNpbHQgZGVwb3NpdHMgYW5kIHN0YWduYW50IHBvb2xzIHRoYXQgY2hva2VkIHVy"
        "YmFuIGZvdW50YWlucy4KCldoZXJlIHJvdXRlcyBjcm9zc2VkIGRlZXAgcml2ZXIgdmFsbGV5cywgYnVpbGRl"
        "cnMgcmFpc2VkIHRpZXJlZCBzdG9uZSBhcmNhZGVzIHVzaW5nIHByZWNpc2VseSBkcmVzc2VkIHRyYXZlcnRp"
        "bmUgd2VkZ2VzIGFuZCB3YXRlcnByb29mIHZvbGNhbmljIG1vcnRhciBtaXhlZCB3aXRoIGNydXNoZWQgdGls"
        "ZSBkdXN0LiBXaGVyZXZlciBzdGVlcCByaWRnZXMgYmxvY2tlZCB0aGUgbGluZSwgd29ya2VycyBzYW5rIHZl"
        "cnRpY2FsIHZlbnRpbGF0aW9uIHNoYWZ0cyBhbmQgY2hpc2VsZWQgbG9uZyBzdWJ0ZXJyYW5lYW4gdHVubmVs"
        "cyBieSB0aGUgc21va3kgbGlnaHQgb2Ygb2xpdmUtb2lsIGxhbXBzLCBtZWV0aW5nIGFjY3VyYXRlbHkgZnJv"
        "bSBvcHBvc2l0ZSBoaWxsc2lkZXMuIE9uY2UgY29vbCB3YXRlciByZWFjaGVkIGRpc3RyaWJ1dGlvbiBiYXNp"
        "bnMgaW5zaWRlIGNpdHkgd2FsbHMsIGxlYWQgYW5kIHRlcnJhY290dGEgcGlwZXMgZmVkIHB1YmxpYyBiYXRo"
        "aG91c2VzLCBuZWlnaGJvcmhvb2Qgd2VsbHMsIGdyYWluIG1pbGxzLCBhbmQgcHJpdmF0ZSBjb3VydHlhcmRz"
        "IGluIHN0cmljdCBwcmlvcml0eSBvcmRlci4gRXZlbiBkdXJpbmcgc3VtbWVyIGRyb3VnaHRzLCBjb250aW51"
        "b3VzIG92ZXJmbG93IGZsdXNoZWQgc3RyZWV0IGRyYWlucyBjbGVhbiwgc3VwcG9ydGluZyBkZW5zZSBjaXZp"
        "YyBwb3B1bGF0aW9ucyBmYXIgYmV5b25kIHdoYXQgbG9jYWwgd2VsbHMgb3IgbXVkZHkgcml2ZXJiYW5rcyBj"
        "b3VsZCBldmVyIHN1c3RhaW4gb24gdGhlaXIgb3duLg=="
    ),
    (
        "RHVyaW5nIHRoZSBxdWlldCBob3VycyBiZWZvcmUgZGF3biBpbiB0aGUgbGF0ZSBlaWdodGVlbnRoIGNlbnR1"
        "cnksIGRlZGljYXRlZCBjb21ldCBodW50ZXJzIHN3ZXB0IGJhY2t5YXJkIGdhcmRlbnMgd2l0aCBicmFzcy10"
        "dWJlZCByZWZsZWN0aW5nIHRlbGVzY29wZXMgcGVyY2hlZCBvbiBzdHVyZHkgb2FrIHRyaXBvZHMuIFVubGlr"
        "ZSBwcm9mZXNzaW9uYWwgb2JzZXJ2YXRvcmllcyBmb2N1c2VkIG9uIHN0YXIgY2F0YWxvZ3MgZm9yIG1hcml0"
        "aW1lIG5hdmlnYXRpb24sIGFtYXRldXIgc2t5d2F0Y2hlcnMgbWVtb3JpemVkIGZhaW50IG5lYnVsYWUgYW5k"
        "IHN0YXIgY2x1c3RlcnMgc28gYW55IGJsdXJyeSBuZXcgdmlzaXRvciBkcmlmdGluZyBhY3Jvc3MgZmFtaWxp"
        "YXIgY29uc3RlbGxhdGlvbnMgc3Rvb2Qgb3V0IGltbWVkaWF0ZWx5LiBCZWNhdXNlIGVhcmx5IHNwZWN1bHVt"
        "IG1ldGFsIG1pcnJvcnMgdGFybmlzaGVkIHF1aWNrbHkgaW4gZGFtcCBuaWdodCBhaXIsIG9ic2VydmVycyBv"
        "ZnRlbiBjYXN0LCBncm91bmQsIGFuZCBoYW5kLXBvbGlzaGVkIHNwYXJlIGRpc2tzIGluc2lkZSBiYXNlbWVu"
        "dCB3b3Jrc2hvcHMgdW50aWwgdGhlaXIgZmluZ2VydGlwcyBhY2hlZCBmcm9tIHJvdWdlIHBvbGlzaGluZyBw"
        "YXN0ZS4KCkV2ZXJ5IGNsZWFyIG1vb25sZXNzIG5pZ2h0IGRlbWFuZGVkIHRoaWNrIHdvb2xlbiBjb2F0cywg"
        "ZmluZ2VybGVzcyBtaXR0ZW5zLCBhbmQgYSBkaW0gbGFudGVybiBzaGllbGRlZCB3aXRoIHJlZCBzaWxrIHRv"
        "IHByb3RlY3QgZGFyay1hZGFwdGVkIGV5ZXMgd2hpbGUgc2tldGNoaW5nIGZpZWxkIG1hcHMuIFdoZW4gYW4g"
        "dW5mYW1pbGlhciBzbXVkZ2Ugc2hpZnRlZCBub3RpY2VhYmx5IHJlbGF0aXZlIHRvIG5laWdoYm9yaW5nIHN0"
        "YXJzIG92ZXIgdHdvIG9yIHRocmVlIGhvdXJzLCB0aGUgZGlzY292ZXJlciBjYXJlZnVsbHkgcmVjb3JkZWQg"
        "aXRzIGFuZ3VsYXIgY29vcmRpbmF0ZXMsIHRhaWwgYnJpZ2h0bmVzcywgYW5kIGVzdGltYXRlZCBkaXJlY3Rp"
        "b24gYmVmb3JlIHJ1c2hpbmcgbGV0dGVycyB0byBuYXRpb25hbCBzY2llbnRpZmljIHNvY2lldGllcy4gT3Zl"
        "ciBwYXRpZW50IGRlY2FkZXMgb2YgbWV0aG9kaWNhbCBzd2VlcHMsIHRoZXNlIG5vY3R1cm5hbCBvYnNlcnZl"
        "cnMgY2hhcnRlZCBkb3plbnMgb2YgcGVyaW9kaWMgY29tZXRzLCBjYXRhbG9nZWQgZG91YmxlIHN0YXJzIG9y"
        "Yml0aW5nIG9uZSBhbm90aGVyLCBhbmQgaW5zcGlyZWQgb3B0aWNpYW5zIHRvIHJlZmluZSBjcmlzcCBhY2hy"
        "b21hdGljIGdsYXNzIGxlbnNlcyB0aGF0IHJldmVhbGVkIGRpc3RhbnQgcGxhbmV0YXJ5IG1vb25zIGFuZCBk"
        "ZWxpY2F0ZSByaW5ncyBpbiBicmVhdGh0YWtpbmcgY2xhcml0eS4="
    ),
    (
        "TG9uZyBiZWZvcmUgc3VwZXJtYXJrZXQgc2hlbHZlcyBzdGFuZGFyZGl6ZWQgcHJvZHVjZSBhcm91bmQgYSBo"
        "YW5kZnVsIG9mIHVuaWZvcm0gdmFyaWV0aWVzLCBydXJhbCBvcmNoYXJkaXN0cyBjdWx0aXZhdGVkIGh1bmRy"
        "ZWRzIG9mIGRpc3RpbmN0IGhlaXJsb29tIGFwcGxlIHRyZWVzIHByaXplZCBmb3Igd2lsZGx5IGRpZmZlcmVu"
        "dCBzZWFzb25zLCB0ZXh0dXJlcywgYW5kIGZsYXZvcnMuIFNvbWUgY3Jpc3AgcnVzc2V0IGFwcGxlcyByaXBl"
        "bmVkIGxhdGUgaW4gT2N0b2JlciBhbmQga2VwdCBmaXJtIGluc2lkZSBjb29sIHJvb3QgY2VsbGFycyBhbGwg"
        "dGhlIHdheSB0aHJvdWdoIE1hcmNoLCB3aGVyZWFzIHRlbmRlciBzdW1tZXIgdmFyaWV0aWVzIGJydWlzZWQg"
        "ZWFzaWx5IGFuZCB3ZW50IHN0cmFpZ2h0IGludG8gY2lkZXIgcHJlc3NlcyBvciBjb3BwZXIgamVsbHkga2V0"
        "dGxlcyB3aXRoaW4gZGF5cyBvZiBwaWNraW5nLiBCZWNhdXNlIGFwcGxlIHNlZWRzIG5ldmVyIGdyb3cgdHJ1"
        "ZSB0byB0aGUgcGFyZW50IHRyZWUsIGdyb3dlcnMgcHJlc2VydmVkIGZhdm9yaXRlIHN0cmFpbnMgYnkgZ3Jh"
        "ZnRpbmcgZG9ybWFudCB3aW50ZXIgdHdpZ3Mgb250byBoYXJkeSByb290c3RvY2tzIHdpdGggc2hhcnAgcHJ1"
        "bmluZyBrbml2ZXMgYW5kIG1lbHRlZCBiZWVzd2F4LgoKU3ByaW5nIGJsb3Nzb20gdGltZSB0dXJuZWQgaGls"
        "bHNpZGUgcm93cyBpbnRvIGJ1enppbmcgY2xvdWRzIG9mIHNvbGl0YXJ5IG1hc29uIGJlZXMsIGJ1bWJsZWJl"
        "ZXMsIGFuZCBob25leWJlZXMgY2FycnlpbmcgZ29sZGVuIHBvbGxlbiBmcm9tIHBpbmsgYnVkcyB0byB3aGl0"
        "ZSBmbG93ZXJzIGFjcm9zcyBjb21wYXRpYmxlIG5laWdoYm9yaW5nIGN1bHRpdmFycy4gT3JjaGFyZCBrZWVw"
        "ZXJzIHdhdGNoZWQgYmxvc3NvbSBjYWxlbmRhcnMgY2xvc2VseSwga25vd2luZyB0aGF0IGEgc3VkZGVuIGxh"
        "dGUgZnJvc3QgaW4gTWF5IGNvdWxkIGJsYWNrZW4gb3BlbiBwaXN0aWxzIGFuZCBydWluIGFuIGVudGlyZSBh"
        "dXR1bW4gaGFydmVzdCBvdmVybmlnaHQuIFRvZGF5LCBib3RhbmljYWwgcHJlc2VydmF0aW9uaXN0cyBoaWtl"
        "IGFiYW5kb25lZCBmYXJtc3RlYWRzIGFuZCBvdmVyZ3Jvd24gc3RvbmUgd2FsbHMgc2VhcmNoaW5nIGZvciBn"
        "bmFybGVkIGNlbnR1cnktb2xkIHRyZWVzIHN0aWxsIGJlYXJpbmcgZm9yZ290dGVuIHZhcmlldGllcyBuYW1l"
        "ZCBmb3IgbG9jYWwgdmFsbGV5cywgY3Jpc3Agc3BpY2Ugbm90ZXMsIG9yIHJlbWFya2FibGUgcmVzaXN0YW5j"
        "ZSB0byB3ZXQgYmxpZ2h0LiBCeSBjb2xsZWN0aW5nIHdpbnRlciBzY2lvbiB3b29kIGFuZCBjYXRhbG9naW5n"
        "IGxlYWYgc2hhcGVzLCB0aGV5IHNhZmVndWFyZCBnZW5ldGljIGRpdmVyc2l0eSB0aGF0IGZ1dHVyZSBncm93"
        "ZXJzIG1heSB1cmdlbnRseSBuZWVkIGFzIHNoaWZ0aW5nIGNsaW1hdGVzIGNoYWxsZW5nZSBtb2Rlcm4gY3Jv"
        "cHMu"
    ),
]


def _decode_b64(encoded):
    """Decodes an obfuscated base64-encoded UTF-8 string."""
    return base64.b64decode(encoded.encode("ascii")).decode("utf-8")


def _encrypt_caesar(plaintext, shift):
    """Encrypts ASCII letters with a Caesar shift, preserving case and non-letters."""
    out = []
    for ch in plaintext:
        if "a" <= ch <= "z":
            out.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            out.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            out.append(ch)
    return "".join(out)


def _encrypt_vigenere(plaintext, keyword):
    """Encrypts ASCII letters with a Vigenere keyword, advancing only on letters."""
    shifts = [ord(c.lower()) - ord("a") for c in keyword]
    out = []
    key_idx = 0
    for ch in plaintext:
        if "a" <= ch <= "z":
            shift = shifts[key_idx % len(shifts)]
            out.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
            key_idx += 1
        elif "A" <= ch <= "Z":
            shift = shifts[key_idx % len(shifts)]
            out.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
            key_idx += 1
        else:
            out.append(ch)
    return "".join(out)


def _encrypt_substitution(plaintext, key_map):
    """Encrypts ASCII letters via a 26-letter substitution map, preserving case."""
    out = []
    for ch in plaintext:
        if "a" <= ch <= "z":
            out.append(key_map[ch])
        elif "A" <= ch <= "Z":
            out.append(key_map[ch.lower()].upper())
        else:
            out.append(ch)
    return "".join(out)


def _char_accuracy(expected, actual):
    """Computes character-level match percentage between expected and actual strings."""
    max_len = max(len(expected), len(actual))
    if max_len == 0:
        return 100.0
    min_len = min(len(expected), len(actual))
    matches = sum(1 for i in range(min_len) if expected[i] == actual[i])
    return (matches / max_len) * 100.0


def _get_level_hint(min_accuracy, time_limit):
    """Returns a level-appropriate cryptanalysis hint."""
    if min_accuracy >= 100.0 and time_limit is None:
        return (
            "Hint: Try all 26 shifts, compute letter frequencies over alphabetic "
            "characters, and pick the shift minimizing the Chi-squared score against ENGLISH_FREQ."
        )
    if min_accuracy >= 100.0:
        return (
            "Hint: Estimate the keyword length using Index of Coincidence (IoC) across "
            "columns, then solve each column independently as a Caesar cipher."
        )
    return (
        "Hint: Single-letter frequencies alone are ambiguous. Use hill climbing or "
        "simulated annealing with bigram/trigram log-probabilities from "
        "ENGLISH_REFERENCE_TEXT and word checks from COMMON_WORDS."
    )


def evaluate_deciphering(test_cases, decipher_fn, min_accuracy, time_limit=None):
    """Evaluates deciphering accuracy and runtime across a list of (plaintext, ciphertext) cases."""
    accuracies = []
    total_time = 0.0
    all_exact = True

    for idx, (plaintext, ciphertext) in enumerate(test_cases, 1):
        t0 = time.perf_counter()
        try:
            deciphered = decipher_fn(ciphertext)
        except Exception as e:
            print(f"Case {idx}/{len(test_cases)}: Algorithm error: {e}")
            print("Status: FAILED.")
            return
        t1 = time.perf_counter()

        if not isinstance(deciphered, str):
            print(
                f"Status: FAILED. Decipher function must return str, "
                f"got {type(deciphered).__name__}."
            )
            return

        case_time = t1 - t0
        total_time += case_time
        acc = _char_accuracy(plaintext, deciphered)
        accuracies.append(acc)
        if deciphered != plaintext:
            all_exact = False

        print(f"Case {idx}/{len(test_cases)}: {acc:.2f}% accuracy ({case_time:.4f}s)")
        print(f"  Preview: {repr(deciphered[:80])}")

    avg_acc = sum(accuracies) / len(accuracies) if accuracies else 0.0
    print(f"Average Accuracy: {avg_acc:.2f}% (Target: >= {min_accuracy:.1f}% per case)")
    if time_limit is not None:
        print(f"Total Execution Time: {total_time:.4f}s (Limit: {time_limit:.2f}s)")
    else:
        print(f"Total Execution Time: {total_time:.4f}s")

    if min_accuracy >= 100.0:
        accuracy_ok = all_exact
    else:
        accuracy_ok = all(acc >= min_accuracy for acc in accuracies)

    if not accuracy_ok:
        print(
            f"Status: FAILED. Not all cases reached the required {min_accuracy:.1f}% accuracy."
        )
        print(_get_level_hint(min_accuracy, time_limit))
        return

    if time_limit is not None and total_time > time_limit:
        print(f"Status: FAILED. Exceeded time limit of {time_limit:.2f}s (took {total_time:.4f}s).")
        print("Hint: Precompute n-gram tables once and use incremental or fast scoring inside loops.")
        return

    print("Status: PASSED!")


def run_level_1():
    print("--- LEVEL 1: Caesar Cipher (Shift Cipher) ---")
    random.seed(42)
    shifts = random.sample(range(1, 26), len(_LEVEL_1_TESTS_B64))
    random.seed()
    test_cases = []
    for b64_text, shift in zip(_LEVEL_1_TESTS_B64, shifts):
        plaintext = _decode_b64(b64_text)
        ciphertext = _encrypt_caesar(plaintext, shift)
        test_cases.append((plaintext, ciphertext))
    evaluate_deciphering(test_cases, level_1_caesar, min_accuracy=100.0)


def run_level_2():
    print("--- LEVEL 2: Vigenere Cipher (Polyalphabetic Substitution) ---")
    test_cases = []
    for b64_text, b64_key in zip(_LEVEL_2_TESTS_B64, _LEVEL_2_KEYS_B64):
        plaintext = _decode_b64(b64_text)
        keyword = _decode_b64(b64_key)
        ciphertext = _encrypt_vigenere(plaintext, keyword)
        test_cases.append((plaintext, ciphertext))
    evaluate_deciphering(test_cases, level_2_vigenere, min_accuracy=100.0, time_limit=5.0)


def run_level_3():
    print("--- LEVEL 3: Monoalphabetic Substitution Cipher ---")
    random.seed(42)
    alphabet = list("abcdefghijklmnopqrstuvwxyz")
    test_cases = []
    for b64_text in _LEVEL_3_TESTS_B64:
        shuffled = alphabet[:]
        random.shuffle(shuffled)
        key_map = dict(zip(alphabet, shuffled))
        plaintext = _decode_b64(b64_text)
        ciphertext = _encrypt_substitution(plaintext, key_map)
        test_cases.append((plaintext, ciphertext))
    random.seed()
    evaluate_deciphering(test_cases, level_3_substitution, min_accuracy=98.0, time_limit=10.0)


if __name__ == "__main__":
    if CURRENT_LEVEL == 1:
        run_level_1()
    elif CURRENT_LEVEL == 2:
        run_level_2()
    elif CURRENT_LEVEL == 3:
        run_level_3()
    else:
        print("Invalid CURRENT_LEVEL selected.")
