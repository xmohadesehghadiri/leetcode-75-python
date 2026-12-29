"""
Problem: 1768. Merge Strings Alternately

Approach:
Iterate through the strings using the maximum length
and append characters alternately.

Time Complexity: O(n + m)
Space Complexity: O(n + m)
"""


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        max_word = max(len(word1), len(word2))
        min_word = min(len(word1), len(word2))
        result = []

        for letter in range(max_word):
            if letter < min_word:
                result.append(word1[letter] + word2[letter])
            elif letter < len(word2):
                result.append(word2[letter])
            else:
                result.append(word1[letter])

        return "".join(result) 


solution = Solution()

print(solution.mergeAlternately("ab", "pqrs"))
print(solution.mergeAlternately("abcd", "pq"))
print(solution.mergeAlternately("", "abc"))


