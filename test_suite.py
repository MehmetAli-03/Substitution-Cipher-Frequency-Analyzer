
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
    print("[PASS] TC-01: Normal Operation")

    # TC-02: Different Inputs
    mixed = "Khoor! 2026"
    out2 = apply_mapping(mixed, {"K": "H", "H": "E", "O": "L", "R": "O"})
    assert out2 == "Hello! 2026"
    print("[PASS] TC-02: Different Inputs")

    # TC-03: Wrong Mapping
    wrong_out = apply_mapping("WKH", {"W": "X", "K": "Y", "H": "Z"})
    assert wrong_out == "XYZ"
    print("[PASS] TC-03: Wrong Mapping")

    # TC-04: Modified Ciphertext
    orig_top = calculate_frequencies("AAAA BB")[0][0]
    mod_top = calculate_frequencies("AAAA BBBBB")[0][0]
    assert orig_top == "A" and mod_top == "B"
    print("[PASS] TC-04: Modified Ciphertext")

    # TC-05: Invalid Input
    try:
        calculate_frequencies("12345 !@#$% üğşçö")
        assert False, "Expected ValueError was not raised."
    except ValueError:
        print("[PASS] TC-05: Invalid Input")

    # TC-06: Empty String
    try:
        calculate_frequencies("")
        assert False, "Expected ValueError was not raised."
    except ValueError:
        print("[PASS] TC-06: Empty String")

    # TC-07: Whitespace Only
    try:
        calculate_frequencies("   ")
        assert False, "Expected ValueError was not raised."
    except ValueError:
        print("[PASS] TC-07: Whitespace Only")

    # TC-08: Numbers Only
    try:
        calculate_frequencies("123456789")
        assert False, "Expected ValueError was not raised."
    except ValueError:
        print("[PASS] TC-08: Numbers Only")

    # TC-09: Special Characters Only
    try:
        calculate_frequencies("!@#$%^&*")
        assert False, "Expected ValueError was not raised."
    except ValueError:
        print("[PASS] TC-09: Special Characters Only")

    print("\nAll 9 test cases completed successfully.")


if __name__ == "__main__":
    run_tests()

