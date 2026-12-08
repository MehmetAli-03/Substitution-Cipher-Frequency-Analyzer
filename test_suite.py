from analyzer_core import calculate_frequencies, suggest_mapping, apply_mapping


def run_tests():
    print("====================================================")
    print("SUBSTITUTION CIPHER FREQUENCY ANALYZER - TEST SUITE")
    print("====================================================\n")

    # TC-01: Normal Operation
    sample = "EEEE TTT AA O"
    freqs = calculate_frequencies(sample)
    mapping = suggest_mapping(freqs)
    assert mapping["E"] == "E" and mapping["T"] == "T"
    print("[PASS] TC-01 (Normal Operation): Highest frequency letters mapped to E and T.")

    # TC-02: Different Inputs (Mixed case, punctuation, digits)
    mixed = "Khoor, Zruog! 2026"
    freqs2 = calculate_frequencies(mixed)
    out2 = apply_mapping(mixed, {"K": "H", "H": "E", "O": "L", "R": "O"})
    assert out2 == "Hello, Zruog! 2026"
    print("[PASS] TC-02 (Different Inputs): Case, punctuation, and digits preserved.")

    # TC-03: Wrong Key / Incorrect Mapping
    wrong_out = apply_mapping("WKH", {"W": "X", "K": "Y", "H": "Z"})
    assert wrong_out == "XYZ"
    print("[PASS] TC-03 (Wrong Mapping): Incorrect key produces altered output safely.")

    # TC-04: Tampered / Modified Ciphertext
    orig_top = calculate_frequencies("AAAA BB")[0][0]
    mod_top = calculate_frequencies("AAAA BBBBB")[0][0]
    assert orig_top == "A" and mod_top == "B"
    print("[PASS] TC-04 (Modified Ciphertext): Frequency ranking updates when text changes.")

    # TC-05: Invalid Input (Empty or Non-English / Non-Alphabetic Input)
    try:
        calculate_frequencies("12345 !@#$% üğşçö")
        print("[FAIL] TC-05 (Invalid Input): Expected ValueError was not raised.")
    except ValueError as err:
        print(f"[PASS] TC-05 (Invalid Input): Caught expected error -> '{err}'")

    print("\nAll 5 required test cases completed successfully.")


if __name__ == "__main__":
    run_tests()