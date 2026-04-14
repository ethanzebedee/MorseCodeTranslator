"""Morse code translator using a binary tree and prefix trie.

This module supports:
- encoding text into Morse code
- decoding Morse code into text
- storing and validating words with a prefix trie
- decoding individual Morse code symbols using a binary tree
"""

from __future__ import annotations

from typing import Dict, Iterable, List, Optional

MORSE_CODE: Dict[str, str] = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.',
    '!': '-.-.--', '/': '-..-.', '(': '-.--.', ')': '-.--.-', '&': '.-...',
    ':': '---...', ';': '-.-.-.', '=': '-...-', '+': '.-.-.', '-': '-....-',
    '_': '..--.-', '"': '.-..-.', '$': '...-..-', '@': '.--.-.',
}

REVERSE_MORSE: Dict[str, str] = {code: char for char, code in MORSE_CODE.items()}


class TrieNode:
    def __init__(self) -> None:
        self.children: Dict[str, TrieNode] = {}
        self.is_word: bool = False


class WordTrie:
    """Prefix trie for fast word lookup and prefix matching."""

    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for letter in word:
            if letter not in node.children:
                node.children[letter] = TrieNode()
            node = node.children[letter]
        node.is_word = True

    def contains(self, word: str) -> bool:
        node = self.root
        for letter in word:
            node = node.children.get(letter)
            if node is None:
                return False
        return node.is_word

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for letter in prefix:
            node = node.children.get(letter)
            if node is None:
                return False
        return True

    def _collect_words(self, node: TrieNode, prefix: str, results: List[str]) -> None:
        if node.is_word:
            results.append(prefix)
        for letter, child in node.children.items():
            self._collect_words(child, prefix + letter, results)

    def words_with_prefix(self, prefix: str) -> List[str]:
        node = self.root
        for letter in prefix:
            node = node.children.get(letter)
            if node is None:
                return []
        results: List[str] = []
        self._collect_words(node, prefix, results)
        return results


class BinaryTreeNode:
    def __init__(self, symbol: Optional[str] = None) -> None:
        self.symbol = symbol
        self.dot: Optional[BinaryTreeNode] = None
        self.dash: Optional[BinaryTreeNode] = None


class MorseBinaryTree:
    """Binary tree for Morse code decoding."""

    def __init__(self) -> None:
        self.root = BinaryTreeNode()
        self._build_tree()

    def _build_tree(self) -> None:
        for symbol, code in MORSE_CODE.items():
            self._insert(code, symbol)

    def _insert(self, code: str, symbol: str) -> None:
        node = self.root
        for signal in code:
            if signal == '.':
                if node.dot is None:
                    node.dot = BinaryTreeNode()
                node = node.dot
            elif signal == '-':
                if node.dash is None:
                    node.dash = BinaryTreeNode()
                node = node.dash
            else:
                raise ValueError(f"Invalid Morse signal: {signal}")
        node.symbol = symbol

    def decode(self, code: str) -> str:
        node = self.root
        for signal in code:
            if signal == '.':
                node = node.dot
            elif signal == '-':
                node = node.dash
            else:
                raise ValueError(f"Invalid Morse signal: {signal}")
            if node is None:
                raise ValueError(f"Unknown Morse sequence: {code}")
        if node.symbol is None:
            raise ValueError(f"Incomplete Morse sequence: {code}")
        return node.symbol


class MorseTrieTranslator:
    """Translate between text and Morse code using a trie and binary tree."""

    LETTER_SEPARATOR = ' '
    WORD_SEPARATOR = ' / '

    def __init__(self, dictionary: Optional[Iterable[str]] = None) -> None:
        self.morse_tree = MorseBinaryTree()
        self.word_trie = WordTrie()
        if dictionary is not None:
            for word in dictionary:
                self.add_word(word)

    def add_word(self, word: str) -> None:
        cleaned = word.strip().upper()
        if cleaned:
            self.word_trie.insert(cleaned)

    def encode_text(self, text: str) -> str:
        words = []
        for word in text.strip().split():
            letters = []
            for char in word.upper():
                if char not in MORSE_CODE:
                    raise ValueError(f"Unsupported character for Morse encoding: {char}")
                letters.append(MORSE_CODE[char])
            words.append(self.LETTER_SEPARATOR.join(letters))
        return self.WORD_SEPARATOR.join(words)

    def decode_morse(self, morse: str) -> str:
        decoded_words: List[str] = []
        raw_words = [w.strip() for w in morse.strip().split('/')]  # allow '/' as a word separator
        for raw_word in raw_words:
            if not raw_word:
                continue
            decoded_letters = []
            for letter_code in raw_word.strip().split(self.LETTER_SEPARATOR):
                if not letter_code:
                    continue
                decoded_letters.append(self.morse_tree.decode(letter_code))
            decoded_word = ''.join(decoded_letters)
            decoded_words.append(decoded_word)
        return ' '.join(decoded_words)

    def is_word_known(self, word: str) -> bool:
        return self.word_trie.contains(word.upper())

    def words_starting_with(self, prefix: str) -> List[str]:
        return self.word_trie.words_with_prefix(prefix.upper())


def example_usage() -> None:
    dictionary = [
        'HELLO', 'WORLD', 'SOS', 'OPENAI', 'PYTHON', 'TEST', 'CODE', 'MORSE', 'TREE', 'TRIE'
    ]
    translator = MorseTrieTranslator(dictionary)

    text = 'HELLO WORLD'
    morse = translator.encode_text(text)
    print('Text:', text)
    print('Encoded Morse:', morse)

    decoded = translator.decode_morse(morse)
    print('Decoded text:', decoded)
    print('Known word HELLO:', translator.is_word_known('HELLO'))
    print('Prefix TR words:', translator.words_starting_with('TR'))

    sample = '... --- ... / .--. -.-- - .... --- -.'
    print('Sample Morse:', sample)
    print('Decoded sample:', translator.decode_morse(sample))


def interactive_translate() -> None:
    translator = MorseTrieTranslator([
        'HELLO', 'WORLD', 'SOS', 'OPENAI', 'PYTHON', 'TEST', 'CODE', 'MORSE', 'TREE', 'TRIE'
    ])

    print('Morse Translator Interactive Mode')
    print('Enter a line of text to encode, or enter a Morse string to decode.')
    print('Use spaces between letters and / between words for Morse. Leave blank to exit.')

    while True:
        user_input = input('\nText or Morse> ').strip()
        if not user_input:
            print('Goodbye.')
            break

        # Heuristic: treat input as Morse if it contains '.' or '-' and spaces or '/'
        if any(symbol in user_input for symbol in '.-') and not any(letter.isalpha() for letter in user_input.replace('.', '').replace('-', '').replace(' ', '').replace('/', '')):
            try:
                decoded = translator.decode_morse(user_input)
                print('Decoded text:', decoded)
            except ValueError as error:
                print('Error decoding Morse:', error)
        else:
            try:
                encoded = translator.encode_text(user_input)
                print('Encoded Morse:', encoded)
            except ValueError as error:
                print('Error encoding text:', error)


if __name__ == '__main__':
    interactive_translate()
