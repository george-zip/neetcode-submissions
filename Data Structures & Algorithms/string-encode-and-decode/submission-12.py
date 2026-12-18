class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(
            [f"{len(s)}#{s}" for s in strs]
        )

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            word_len_idx = s.index("#", i)
            word_len = int(s[i:word_len_idx])
            word = s[word_len_idx+1:word_len_idx+word_len+1]
            result.append(word)
            i = word_len_idx+word_len+1
        return result