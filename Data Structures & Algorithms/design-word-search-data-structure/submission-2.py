class WordDictionary:

    def __init__(self):
        self.words = {}

    def addWord(self, word: str) -> None:
        current = self.words
        for c in word:
            if c not in current:
                current[c] = {}
            current = current[c]
        current["end"] = True



    def search(self, word: str) -> bool:
        def _traverse(current, i):
            if i >= len(word):
                return "end" in current
            c = word[i]
            if c == ".":
                for key in current:
                    if key != "end":
                        if _traverse(current[key], i + 1):
                            return True
                return False
            elif c not in current:
                return False
            else:
                return _traverse(
                    current[c],
                    i + 1
                )
        return _traverse(self.words, 0)
        
