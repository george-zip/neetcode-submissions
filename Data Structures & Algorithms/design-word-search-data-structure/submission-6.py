class WordDictionary:

    def __init__(self):
        self.trie = {}

    def addWord(self, word: str) -> None:
        current = self.trie
        for c in word:
            if c not in current:
                current[c] = {}
            current = current[c]
        current["end"] = True


    def search(self, word: str) -> bool:
        def helper(i, current):
            if i >= len(word):
                return "end" in current
            c = word[i]
            if c == '.':
                for possible in current:
                    if possible != "end":
                        if helper(i + 1, current[possible]):
                            return True
            elif c in current:
                return helper(i + 1, current[c])        
            return False               
        return helper(0, self.trie)
