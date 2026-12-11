from dataclasses import dataclass
from typing import List

@dataclass
class Node:
    val: str
    neighbors: list["Node"]
    
    
def add_word_to_trie(word: str, trie: dict):
    current = trie
    for c in word:
        if c not in current:
            current[c] = {}
        current = current[c]
    current["end"] = True    
    
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        nodes_by_char: dict[str, list[Node]] = {}
        nodes_by_pos: dict[tuple[int, int], Node] = {}
        for rn, row in enumerate(board):
            for cn, val in enumerate(row):
                node = Node(val, [])
                nodes_by_char.setdefault(val, []).append(node)
                nodes_by_pos[(rn, cn)] = node
        for rn, row in enumerate(board):
            for cn, val in enumerate(row):
                node = nodes_by_pos[(rn, cn)]
                if rn > 0:
                    neighbor = nodes_by_pos[(rn - 1, cn)]
                    node.neighbors.append(neighbor)
                if rn < len(board) - 1:
                    neighbor = nodes_by_pos[(rn + 1, cn)]                    
                    node.neighbors.append(neighbor)
                if cn > 0:
                    neighbor = nodes_by_pos[(rn, cn - 1)]
                    node.neighbors.append(neighbor)
                if cn < len(board[0]) - 1:
                    neighbor = nodes_by_pos[(rn, cn + 1)]
                    node.neighbors.append(neighbor)
        answer = set()
        word_trie = {}
        for word in words:
            add_word_to_trie(word, word_trie)
            
        def find_words(node: Node, current: dict, seen: set, word: str):
            if "end" in current:
                answer.add(word)
            seen.add(id(node))
            for letter in current:
                for n in node.neighbors:
                    if n.val == letter and id(n) not in seen:                        
                        find_words(
                            n,
                            current[letter],
                            seen,
                            word + letter
                        )
            seen.remove(id(node))
        
        for letter in word_trie:
            if letter in nodes_by_char:
                for starting_point in nodes_by_char[letter]:
                    find_words(
                        starting_point, 
                        word_trie[letter],
                        set(),
                        letter
                    )
        return list(answer)       
    

