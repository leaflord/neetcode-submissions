class TrieNode:
    def __init__(self, chills = None) :
        if not chills:
            chills = dict()
        self.chills = chills


class WordDictionary:
    """
    uno, implement a trie
    duo, implement a recursive search
    """

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for letter in word:
            if letter not in curr.chills:
                curr.chills[letter] = TrieNode()
            curr = curr.chills[letter]
        curr.chills[0] = True #EOF
        

    def search(self, word: str) -> bool:
        def dfs(root, word, idx = 0):
            if root is True:
                return idx == len(word) - 1
            curr = root
            for i in range(idx, len(word)):
                letter = word[i]
                if letter == '.':
                    return any(dfs(subcurr, word, i+1) for subcurr in curr.chills.values())
                elif letter not in curr.chills:
                    return False
                curr = curr.chills[letter]
            return 0 in curr.chills
        return dfs(self.root, word)