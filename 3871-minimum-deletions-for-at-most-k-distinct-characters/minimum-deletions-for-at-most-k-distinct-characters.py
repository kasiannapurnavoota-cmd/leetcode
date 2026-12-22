class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f = {}
        for i in s:
            if i in f:
                f[i] += 1
            else:
                f[i] = 1

        d = 0
        rem = len(f)
        f = dict(sorted(f.items(), key=lambda item: item[1]))

        for i in f:
            if rem <= k:
                return d
            d += f[i]
            rem -= 1
            
        return d
