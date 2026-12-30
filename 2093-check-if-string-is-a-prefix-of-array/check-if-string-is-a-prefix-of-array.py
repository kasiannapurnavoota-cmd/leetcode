class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        a=[words[0]]
        for i in range(1,len(words)):
            a.append(a[-1]+words[i])
        return s in a
        