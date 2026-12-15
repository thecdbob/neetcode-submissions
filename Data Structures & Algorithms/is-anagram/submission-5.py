class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        letters = dict()
        for char in s:
            letters[char] = letters.get(char, 0) + 1
        for char in t:
            if letters.get(char) == None:
                return False
            letters[char] = letters.get(char) - 1
        for char in letters.values():
            if char != 0:
                return False
        return True
        