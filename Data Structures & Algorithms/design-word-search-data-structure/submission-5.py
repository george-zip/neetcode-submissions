class WordDictionary:

    def __init__(self):
        self.trie = {}

    def _search_trie(self, word, i, current) -> bool:
        if i == len(word):
            return "end" in current
        # print(f"{word[i]=}")
        c = word[i]
        if c == ".":
            for possible in current:
                if possible == "end":
                    continue
                # print(f"{i=},{possible=}")
                if self._search_trie(
                    word,
                    i + 1,
                    current[possible]
                ):
                    return True
        else:
            if c in current:
                return self._search_trie(word, i + 1, current[c])
        return False
    

    def addWord(self, word: str) -> None:
        if not word:
            return
        current = self.trie
        for c in word:
            if c not in current:
                current[c] = {}
            current = current[c]
        current["end"] = True

    def search(self, word: str) -> bool:
        return self._search_trie(word, 0, self.trie)
