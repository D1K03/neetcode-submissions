class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        min_len = len(min(strs, key=len))
        longest_pre = ""

        for i in range(min_len):
            curr = ""
            print(curr == False)
            for j in range(len(strs)):
                if not curr:
                    curr = strs[j][i]
                    continue

                if strs[j][i] != curr:
                    return longest_pre
            longest_pre += curr
        
        return longest_pre


    """
    curr = 'b'


    """