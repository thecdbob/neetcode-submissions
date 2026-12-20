class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for word in strs:
            letterCount = [0] * 26
            for letter in word:
                letterCount[ord(letter) - ord("a")] += 1
            letterTuple = tuple(letterCount)
            if letterTuple in anagrams:
                anagrams.get(letterTuple).append(word)
            else:
                anagrams[letterTuple] = [word]
        return list(anagrams.values())

