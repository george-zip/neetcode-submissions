from collections import namedtuple

def add_word_to_trie(word, trie):
    current = trie
    for letter in word:
        if letter not in current:
            current[letter] = {}
        current = current[letter]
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
        word_trie = {}
        for word in words:
            add_word_to_trie(word, word_trie)
        output = []

        def find_words(current, this_square, seen):
            word = current.pop("end", None)
            if word is not None:
                output.append(word)
            seen.add(this_square)
            for letter in current:
                for neighbor in matching_neighbors(board, this_square, letter):
                    if neighbor not in seen:
                        find_words(current[letter], neighbor, seen)
            seen.remove(this_square)

        for rn, row in enumerate(board):
            for cn, letter in enumerate(row):
                if letter in word_trie:
                    find_words(word_trie[letter], Coordinate(rn, cn), set())

        return output