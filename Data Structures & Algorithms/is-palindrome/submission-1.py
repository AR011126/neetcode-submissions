class Solution:
    def isPalindrome(self, s: str) -> bool:
        #I think palindroms instantly point towards two pointers, check each then move in one mainting a while loop which breaks once the middle is reached which returns true else false
        #we only need to consider alphanumeric so lets strip and remove any uncessary characters
        s1 = "".join(filter(str.isalnum, s))
        print(s1)
        l = 0
        r = len(s1) - 1

        while l <= r:
            if s1[l].lower() == s1[r].lower():
                #No we need to move them each in one
                #we also need to account for the spaces
                
                l += 1
                r -=1

            else:
                return False




        return True 