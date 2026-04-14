# Morse Code Binary Tree Translator

This repository contains a Python-based Morse code translator that demonstrates two classic data structures:

- **Trie (prefix tree)** for storing and validating words
- **Binary tree** for decoding Morse code symbols

## What this project does

The `morse_trie_translator.py` module can:

- Encode plain text into Morse code
- Decode Morse code back into plain text
- Store known words in a prefix trie for quick lookup
- Decode individual Morse letters using a binary tree built from the Morse alphabet

## Why use a Trie?

A trie, or prefix tree, is a tree-like data structure that stores words by their prefixes. Each branch represents a letter, and words share common prefixes.

Benefits:

- Fast prefix queries
- Efficient word lookup
- Useful for autocomplete and dictionary-style word validation

In this project, the trie is used to store known words and test whether a given word exists.

## Why use a Binary Tree for Morse code?

Morse code is naturally binary: each symbol is either a dot (`.`) or a dash (`-`).
A binary tree can represent this by using:

- left child for `.` (dot)
- right child for `-` (dash)

Each node in the tree corresponds to a partial Morse sequence. A complete path from the root to a node spells out a Morse letter.

## Morse code binary tree example

![Morse code binary tree](morse_tree.svg)

The example tree above shows the first few levels of the Morse binary tree:

- `E` is `.`
- `T` is `-`
- `I` is `..`
- `A` is `.-`
- `N` is `-.`
- `M` is `--`

## Running the translator

From the repository directory, run:

```bash
python3 morse_trie_translator.py
```

The script starts in interactive mode, letting you type either plain text or Morse code.

### Input rules

- Type plain text to encode it into Morse
- Type Morse code using `.` and `-`
- Use spaces between letters
- Use `/` between words
- Leave the input blank to exit

Example Morse input:

```text
... --- ... / .--. -.-- - .... --- -.
```

## Files

- `morse_trie_translator.py` — main translator module
- `README.md` — this guide
- `morse_tree.svg` — example Morse code binary tree image
