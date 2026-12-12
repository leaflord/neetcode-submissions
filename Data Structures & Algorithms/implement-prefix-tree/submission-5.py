class PrefixTree:
    """
    In a trie, each letter is stored in 26-tree. assuming all lowercase.
    """

    def __init__(self):
        self.root = [None]*27 # extra for \0
        pass

    def insert(self, word: str) -> None:
        curr = self.root
        for letter in word.lower():
            offset = ord(letter) - ord('a') + 1
            if not curr[offset]:
                curr[offset] = [None]*27
            curr = curr[offset]
        curr[0] = True

    
    def search(self, word: str) -> bool:
        curr = self.root
        for letter in word.lower():
            offset = ord(letter) - ord('a') + 1
            if not curr[offset]:
                return False
            curr = curr[offset]
        return curr[0] is True

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for letter in prefix.lower():
            offset = ord(letter) - ord('a') + 1
            if not curr[offset]:
                return False
            curr = curr[offset]
        return True