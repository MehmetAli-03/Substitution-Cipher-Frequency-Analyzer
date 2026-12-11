
# Substitution Cipher Frequency Analyzer

A desktop cryptanalysis prototype built with Python and Tkinter to demonstrate how monoalphabetic substitution ciphers can be analyzed and broken using English letter frequency distributions.

## Group Members

- **Muhammet Emir Yıldız** (221504014) — Group Leader, Core Frequency Analysis & Mapping Logic (`analyzer_core.py`)
- **Mehmet Ali Külek** (221504018) — Graphical User Interface & Interactive Controls (`main_gui.py`)
- **Songül Yılmaz** (231504810) — Input Validation, Automated Test Suite & Documentation (`test_suite.py`)

## Requirements

- Python 3.8 or higher
- Standard libraries only (`tkinter`, `collections`)
- No third-party package installation required.

## How to Run

1. Clone or download the repository.
2. Open a terminal inside the project directory.
3. Run the application:

   ```bash
   python main_gui.py
   ```

## Automated Testing

The project includes an automated test suite implemented in `test_suite.py`.

Run the tests using:

```bash
python test_suite.py
```

## Test Coverage

The automated test suite covers the following scenarios:

| Test ID | Test Scenario | Expected Behavior |
|---|---|---|
| TC-01 | Normal Operation | Most frequent letters are mapped correctly. |
| TC-02 | Different Inputs | Case, punctuation, and digits are preserved. |
| TC-03 | Wrong Mapping | Incorrect mappings are applied safely. |
| TC-04 | Modified Ciphertext | Frequency rankings update when input changes. |
| TC-05 | Invalid Input | Input without English letters raises ValueError. |
| TC-06 | Empty String | Empty input raises ValueError. |
| TC-07 | Whitespace Only | Whitespace-only input raises ValueError. |
| TC-08 | Numbers Only | Numeric-only input raises ValueError. |
| TC-09 | Special Characters Only | Special-character-only input raises ValueError. |

## Input Validation

The analyzer validates ciphertext before calculating letter frequencies.

- Empty input is rejected.
- Whitespace-only input is rejected.
- Inputs without English alphabetic characters (A-Z) are rejected.
- Valid English letters are analyzed while punctuation, digits, and other characters are preserved.

Invalid input raises a `ValueError` with an explanatory message.
