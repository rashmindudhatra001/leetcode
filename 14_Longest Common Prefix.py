# Write a function to find the longest common prefix string amongst an array of strings.

# If there is no common prefix, return an empty string "".


class Solution:
    def longestCommonPrefix(self, strs):
        # If list is empty, return empty string
        if not strs:
            return ""

        # Take the first string as the initial prefix
        prefix = strs[0]

        # Compare prefix with every other string
        for s in strs[1:]:
            # Reduce prefix until it matches the start of s
            while not s.startswith(prefix):
                prefix = prefix[:-1]  # Remove the last character from prefix
                if not prefix:        # If prefix becomes empty, no common prefix
                    return ""

        # Return the final common prefix
        return prefix



obj = Solution()
print(obj.longestCommonPrefix(["flower","flow","flight"]))  # Output: "fl"
print(obj.longestCommonPrefix(["dog","racecar","car"]))     # Output: ""



'''
1. Input: ["flower","flow","flight"]

"flower" → starts with fl
"flow" → starts with fl
"flight" → starts with fl
Output → "fl"


2.Input: ["dog","racecar","car"]
There is no common prefix at the start of all strings.



'''