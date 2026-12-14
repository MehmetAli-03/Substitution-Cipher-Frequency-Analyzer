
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

    # TC-10: Uppercase Preservation
    upper_out = apply_mapping("HELLO", {"H": "A", "E": "B", "L": "C", "O": "D"})
    assert upper_out == "ABCCD"
    print("[PASS] TC-10: Uppercase Preservation")

    # TC-11: Lowercase Preservation
    lower_out = apply_mapping("hello", {"H": "A", "E": "B", "L": "C", "O": "D"})
    assert lower_out == "abccd"
    print("[PASS] TC-11: Lowercase Preservation")

    # TC-12: Punctuation and Unmapped Characters
    special_out = apply_mapping("H!Z 123", {"H": "A"})
    assert special_out == "A!Z 123"
    print("[PASS] TC-12: Punctuation and Unmapped Characters")

        # TC-13: Frequency Count Accuracy
    freq_count = calculate_frequencies("AAAABB")
    assert freq_count[0][0] == "A"
    assert freq_count[0][1] == 4
    print("[PASS] TC-13: Frequency Count Accuracy")

    # TC-14: Frequency Percentage Accuracy
    freq_percentage = calculate_frequencies("AAAB")
    assert freq_percentage[0][2] == 75.0
    print("[PASS] TC-14: Frequency Percentage Accuracy")

    # TC-15: Frequency Sorting
    sorted_freq = calculate_frequencies("AABBBCCC")
    assert sorted_freq[0][1] == 3
    print("[PASS] TC-15: Frequency Sorting")


    print("\nAll 15 test cases completed successfully.")


if __name__ == "__main__":
    run_tests()

