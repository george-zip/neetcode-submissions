from collections import namedtuple


def add_word_to_trie(word, trie):
    current = trie
    for c in word:
        if c not in current:
            current[c] = {}
        current = current[c]
    current["end"] = word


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
        trie = {}
        for word in words:
            add_word_to_trie(word, trie)
        words_found = []

        def find_words(coordinates, current, seen):
            word = current.pop("end", None)
            if word is not None:
                words_found.append(word)
            seen.add(coordinates)
            for letter in current:
                for neighbor in matching_neighbors(board, coordinates, letter):
                    if neighbor not in seen:
                        find_words(neighbor, current[letter], seen)
            seen.remove(coordinates)

        for rn, row in enumerate(board):
            for cn, letter in enumerate(row):
                if letter in trie:
                    find_words(Coordinate(rn, cn), trie[letter], set())

        return words_found
