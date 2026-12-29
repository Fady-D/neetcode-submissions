class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = defaultdict(list)

        for string in strs:

            counting_list = [0] * 26
            for char in string:
                char_index = ord(char) - ord('a')
                counting_list[char_index] += 1
            map[tuple(counting_list)].append(string)

        return list(map.values())
