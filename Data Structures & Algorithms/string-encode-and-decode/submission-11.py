class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(
            [f"{len(s)}#{s}" for s in strs]
        )

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            num_idx = s.find("#", i)
            word_len = int(s[i:num_idx])
            result.append(s[num_idx+1:num_idx+word_len+1])
            i = num_idx + word_len + 1
        return result