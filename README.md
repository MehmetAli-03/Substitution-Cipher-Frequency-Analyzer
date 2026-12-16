
# Substitution Cipher Frequency Analyzer

## Project Team

| Name | Student ID | Contribution |
|---|---|---|
| Muhammet Emir Yıldız | 221504014 | Group leadership and core cryptanalysis logic |
| Mehmet Ali Külek | 221504018 | GUI development and repository management |
| Songül Yılmaz | 231504810 | Testing, documentation, workflow diagram, and input validation verification |

## Project Overview

The **Substitution Cipher Frequency Analyzer** is a Python-based desktop application designed to help users analyze and understand monoalphabetic substitution ciphers using frequency analysis.

The application counts the occurrences of English letters (A-Z), calculates their frequency percentages, and generates an initial substitution mapping based on standard English letter frequency order.

Users can also manually adjust letter mappings and observe the updated decrypted text preview.

## Project Objectives

- Analyze the frequency of English alphabetic characters (A-Z).
- Calculate the occurrence count and percentage of each letter.
- Sort letters by descending frequency.
- Generate an initial substitution mapping using standard English letter frequency order.
- Allow users to manually modify letter mappings.
- Display the decrypted text preview.
- Validate user input and handle invalid data safely.

## Technologies Used

- **Programming Language:** Python 3
- **GUI Framework:** Tkinter
- **GUI Components:** tkinter.ttk
- **Frequency Analysis:** collections.Counter
- **Testing:** Python automated test suite
- **Version Control:** Git and GitHub

The application uses Python standard libraries and does not require third-party packages.

## Project Structure

```text
Substitution-Cipher-Frequency-Analyzer/
│
├── analyzer_core.py
├── main_gui.py
├── test_suite.py
├── README.md
│
└── screenshots/
```

### File Descriptions

| File | Description |
|---|---|
| `analyzer_core.py` | Contains ciphertext validation, frequency calculation, mapping generation, and substitution functions. |
| `main_gui.py` | Implements the desktop graphical user interface using Tkinter. |
| `test_suite.py` | Contains automated tests for core functionality and input validation. |
| `README.md` | Provides project documentation and execution instructions. |
| `screenshots/` | Stores application and test screenshots, if included. |

## How Frequency Analysis Works

1. The user enters ciphertext or loads the built-in sample text.
2. The application validates the input.
3. The frequency of each English letter (A-Z) is calculated.
4. Frequency percentages are determined.
5. Letters are sorted in descending order of frequency.
6. The program compares ciphertext letter rankings with the standard English frequency order:

   `ETAOINSHRDLCUMWFGYPBVKJXQZ`

7. An initial substitution mapping is generated.
8. The user can manually adjust mappings.
9. The decrypted text preview is updated.

## Input Validation

The analyzer validates ciphertext before calculating letter frequencies.

The following inputs are rejected:

- Empty input.
- Whitespace-only input.
- Numeric-only input.
- Special-character-only input.
- Inputs without English alphabetic characters (A-Z).

Valid English letters are analyzed while punctuation, digits, and other characters are preserved.

Invalid input raises a `ValueError` with an explanatory message. The GUI displays an appropriate validation error message.

## Application Features

### 1. Ciphertext Input

Users can:
- Enter ciphertext manually.
- Paste ciphertext into the input field.
- Load the built-in sample ciphertext.

### 2. Frequency Analysis

The application displays:
- Cipher letter.
- Occurrence count.
- Frequency percentage.
- Suggested mapped plaintext letter.

### 3. Manual Key Adjustment

Users can enter:
- A cipher letter (A-Z).
- A candidate plaintext letter (A-Z).

By clicking **Update Mapping**, the application updates the substitution mapping and decrypted text preview.

The **Reset Mapping** button restores the initial frequency-based mapping.

### 4. Decrypted Text Preview

The application displays the text after applying the current substitution mapping.

Original capitalization, punctuation, digits, spaces, and unmapped characters are preserved.

### 5. Clear All

The Clear All button removes the current ciphertext, frequency results, mapping, and decrypted preview.

## Installation and Execution

### Requirements

- Python 3
- Tkinter

No third-party Python packages are required.

### 1. Clone the Repository

```bash
git clone https://github.com/MehmetAli-03/Substitution-Cipher-Frequency-Analyzer.git
```

### 2. Navigate to the Project Directory

```bash
cd Substitution-Cipher-Frequency-Analyzer
```

### 3. Run the Application

```bash
python main_gui.py
```

On macOS:

```bash
python3 main_gui.py
```

If Tkinter is missing from your Python installation, install the appropriate Tk support for your Python version before running the application.

### 4. Run the Automated Tests

```bash
python test_suite.py
```

On macOS:

```bash
python3 test_suite.py
```

## Test Cases and Results

The automated test suite covers 15 test scenarios.

| Test ID | Scenario | Test Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-01 | Normal Operation | Built-in sample text (157 letters) | Top letters mapped to E, T, A, O | Table and preview generated accurately | PASS |
| TC-02 | Different Inputs | "Khoor! 2026" | Only A-Z counted; symbols preserved | Output matched "Hello! 2026" | PASS |
| TC-03 | Wrong Key Mapping | W→X, K→Y, H→Z | Preview updates safely | Preview updated with no crash | PASS |
| TC-04 | Tampered Ciphertext | Extra B added to "AAAA BB" | Top frequency rank shifts from A to B | Highest rank updated to B | PASS |
| TC-05 | Invalid Input | Empty text or "12345!@#$%" | Validation error displayed | Input Validation Error shown | PASS |
| TC-06 | Empty String | "" | ValueError raised | Empty input rejected | PASS |
| TC-07 | Whitespace Only | " " | ValueError raised | Whitespace-only input rejected | PASS |
| TC-08 | Numbers Only | "1234567890" | ValueError raised | Numeric-only input rejected | PASS |
| TC-09 | Special Characters Only | "!@#$%^&*()" | ValueError raised | Special characters rejected | PASS |
| TC-10 | Uppercase Preservation | "HELLO WORLD" | Uppercase preserved | Output remained uppercase | PASS |
| TC-11 | Lowercase Preservation | "hello world" | Lowercase preserved | Output remained lowercase | PASS |
| TC-12 | Punctuation and Unmapped Characters | Text with punctuation, digits and unmapped letters | Unmapped characters preserved | Symbols and unmapped letters preserved | PASS |
| TC-13 | Frequency Count Accuracy | "AAAB" | A=3, B=1 | Frequency counts matched | PASS |
| TC-14 | Frequency Percentage Accuracy | "AAAB" | A=75%, B=25% | Percentages calculated correctly | PASS |
| TC-15 | Frequency Sorting | Text with different letter frequencies | Descending frequency order | Highest-frequency letter appeared first | PASS |

**Total Test Cases: 15**

**Test Status: All 15 test cases reported as PASS.**

## Limitations

- Frequency analysis is more effective with medium-to-long ciphertext.
- Short messages may not follow standard English letter frequency distributions.
- The application uses single-letter frequency analysis and does not currently implement bigram or trigram analysis.
- The tool is designed for monoalphabetic substitution ciphers and does not support polyalphabetic ciphers such as Vigenère.
- The automatically generated mapping is an initial guess and may require manual refinement.

## Future Improvements

- Bigram and trigram frequency analysis.
- Dictionary-based word recognition.
- Improved automatic substitution mapping.
- More advanced plaintext scoring methods.
- Additional visualization of letter frequency distributions.

## References

1. Stallings, W. *Cryptography and Network Security: Principles and Practice*. Pearson Education.
2. Katz, J., and Lindell, Y. *Introduction to Modern Cryptography*. CRC Press.
3. Python Software Foundation. [Python 3 Standard Library](https://docs.python.org/3/library/).

## AI Assistance Disclosure

AI tools were used for learning, debugging assistance, code explanation, and documentation improvement during the development process. All project implementation, testing, and final verification were reviewed by the project team.
