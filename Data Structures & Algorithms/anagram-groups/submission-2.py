class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # basket = []
        group = {}
        for words in strs:
            sorted_word = "".join(sorted(words))
            group.setdefault(sorted_word,[]).append(words)

        # for i in group:
        #     basket.append(group[i])
        return list(group.values())
