class PrefixTree:

    def __init__(self):
        self.trie = {}

    def insert(self, word: str) -> None:
        current = self.trie
        for c in word:
            if c not in current:
                current[c] = {}
            current = current[c]
        current["end"] = True

    def search(self, word: str) -> bool:
        current = self.trie
        for c in word:
            if c not in current:
                return False
            current = current[c]
        return "end" in current

    def startsWith(self, prefix: str) -> bool:
        current = self.trie
        for c in prefix:
            if c not in current:
                return False
            current = current[c]
        return True        
        