class WordDictionary:

    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True  # marks the end of a word

    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i == len(word):
                return "$" in node

            ch = word[i]
            if ch == ".":
                return any(
                    dfs(child, i + 1)
                    for key, child in node.items()
                    if key != "$"
                )

            return ch in node and dfs(node[ch], i + 1)

        return dfs(self.root, 0) 
