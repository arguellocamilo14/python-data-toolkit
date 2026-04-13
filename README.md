# text_analyzer

A command-line Python tool to analyze and transform text files — no external libraries required.

---

## Features

- Count words, characters, vowels, and consonants in a text file
- Find the most repeated word
- Remove all vowels while preserving original casing
- Convert text to uppercase or lowercase
- Reverse the order of words
- Find and replace any word across the entire file
- Save results back to the original file with `--save`

---

## Requirements

- Python 3.12.3
- No external libraries needed — uses only the Python standard library

---

## Installation

Clone the repository and navigate into it:

```bash
git clone https://github.com/arguellocamilo14/text_analyzer.git
cd text_analyzer
```

No installation or setup required. Run it directly with Python.

---

## Usage

```bash
python text_analyzer.py <file> <mode> [extra_args] [--save]
```

| Mode | Description |
|------|-------------|
| `--stats` | Show word count, character count, vowels, consonants, and most repeated word |
| `--remove_vowels` | Remove all vowels (a, e, i, o, u) while keeping original casing |
| `--uppercase` | Convert all text to uppercase |
| `--lowercase` | Convert all text to lowercase |
| `--invert` | Reverse the order of words |
| `--replace <word> <new_word>` | Replace every occurrence of a word with another |

Add `--save` at the end of any command to append the result to the original file.

---

## Examples

**Analyze a file:**
```bash
python text_analyzer.py story.txt --stats
```
```
Total Words: 10
Total Characters: 41
Total Vowels: 12
Total Consonants: 16
Most repeated word: 'the' with 3 times.
```

**Remove vowels:**
```bash
python text_analyzer.py story.txt --remove_vowels
```
```
Input:  "Hello World"
Output: "Hll Wrld"
```

**Convert to uppercase:**
```bash
python text_analyzer.py story.txt --uppercase
```
```
Input:  "hello world"
Output: "HELLO WORLD"
```

**Reverse word order:**
```bash
python text_analyzer.py story.txt --invert
```
```
Input:  "The quick brown fox"
Output: "fox brown quick The"
```

**Find and replace:**
```bash
python text_analyzer.py story.txt --replace cat dog
```
```
Input:  "The cat sat on the cat mat"
Output: "The dog sat on the dog mat"
```

**Save result to file:**
```bash
python text_analyzer.py story.txt --uppercase --save
python text_analyzer.py story.txt --replace cat dog --save
```

---

## Notes

- `--replace` is case-sensitive: `Cat` and `cat` are treated as different words.
- `--save` appends the result to the file — it does not overwrite the original content.
- `--stats` reports "No one" if no word appears more than once.

---

## License

MIT
