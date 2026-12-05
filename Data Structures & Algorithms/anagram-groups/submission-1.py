class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        buckets = {}
        for word in strs:
            count = [0]*26
            for char in word:
                count[ord(char)-ord('a')]+=1
            key = tuple(count)
            if key not in buckets:
                buckets[key] = []
            buckets[key] = buckets[key] + [word]
        return list(buckets.values())
