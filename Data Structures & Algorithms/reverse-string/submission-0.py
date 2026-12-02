class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        #pointer at end and pointer at start, swap then move pointers in?
        #use a while loop

        l = 0
        r = len(s) - 1

        while l < r:
            x = s[l]
            s[l] = s[r]
            s[r] = x

            l += 1
            r -= 1