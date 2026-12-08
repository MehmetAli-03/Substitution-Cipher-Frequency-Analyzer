from collections import Counter

# Standard English letter frequency order (most frequent to least frequent)
ENGLISH_FREQ_ORDER = "ETAOINSHRDLCUMWFGYPBVKJXQZ"


def validate_ciphertext(text: str) -> str:
    """Validates input text; raises ValueError if empty or contains no English A-Z letters."""
    if not text or not text.strip():
        raise ValueError("Input cannot be empty. Please enter ciphertext to analyze.")
    letters_only = [ch for ch in text if ch.isascii() and ch.isalpha()]
    if len(letters_only) == 0:
        raise ValueError("No English alphabetic characters (A-Z) found in the input.")
    return text


def calculate_frequencies(text: str) -> list:
    """Returns a sorted list of tuples: (cipher_letter, count, percentage)."""
    validate_ciphertext(text)
    letters = [ch.upper() for ch in text if ch.isascii() and ch.isalpha()]
    total = len(letters)
    counts = Counter(letters)

    results = []
    for letter, count in counts.most_common():
        percentage = round((count / total) * 100, 2)
        results.append((letter, count, percentage))
    return results


def suggest_mapping(freq_list: list) -> dict:
    """Maps the most frequent cipher letters to standard English frequency order."""
    mapping = {}
    for idx, (cipher_letter, _, _) in enumerate(freq_list):
        if idx < len(ENGLISH_FREQ_ORDER):
            mapping[cipher_letter] = ENGLISH_FREQ_ORDER[idx]
    return mapping


def apply_mapping(text: str, mapping: dict) -> str:
    """Applies the substitution mapping to text while preserving case and punctuation."""
    output = []
    for ch in text:
        if ch.isascii() and ch.isalpha():
            upper_ch = ch.upper()
            if upper_ch in mapping:
                mapped_char = mapping[upper_ch]
                output.append(mapped_char if ch.isupper() else mapped_char.lower())
            else:
                output.append(ch)
        else:
            output.append(ch)
    return "".join(output)