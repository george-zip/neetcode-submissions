from collections import namedtuple
from typing import List


def process_word(word, current):
    for letter in word:
        if letter not in current:
            current[letter] = {}
        current = current[letter]
    current["end"] = word


def print_trie(trie: dict, prefix: str = "") -> None:
    """Print a nested-dictionary trie as a tree."""
    letters = [key for key in trie if key != "end"]

    for index, letter in enumerate(letters):
        child = trie[letter]
        is_last = index == len(letters) - 1
        connector = "└── " if is_last else "├── "
        terminal = " (end)" if child.get("end") else ""
        print(f"{prefix}{connector}{letter}{terminal}")

        child_prefix = prefix + ("    " if is_last else "│   ")
        print_trie(child, child_prefix)


Coordinate = namedtuple("Coordinate", "row,col")


def matching_neighbors(b, c, letter) -> list[Coordinate]:
    matches = []
    if c.row > 0:
        if b[c.row - 1][c.col] == letter:
            matches.append(Coordinate(c.row - 1, c.col))
    if c.row + 1 < len(b):
        if b[c.row + 1][c.col] == letter:
            matches.append(Coordinate(c.row + 1, c.col))
    if c.col > 0:
        if b[c.row][c.col - 1] == letter:
            matches.append(Coordinate(c.row, c.col - 1))
    if c.col + 1 < len(b[0]):
        if b[c.row][c.col + 1] == letter:
            matches.append(Coordinate(c.row, c.col + 1))
    return matches


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        word_trie = {}
        for word in words:
            process_word(word, word_trie)
        output = []

        def search_for_words(current, coordinates, seen):
            word = current.pop("end", None)
            if word is not None:
                output.append(word)
            seen.add(coordinates)
            for letter in current:
                for neighbor in matching_neighbors(board, coordinates, letter):
                    if neighbor not in seen:
                        search_for_words(
                            current[letter], neighbor, seen
                        )
            seen.remove(coordinates)

        for rn, row in enumerate(board):
            for cn, letter in enumerate(row):
                if letter in word_trie:
                    search_for_words(
                        word_trie[letter],
                        Coordinate(rn, cn),
                        set()
                    )

        return output

