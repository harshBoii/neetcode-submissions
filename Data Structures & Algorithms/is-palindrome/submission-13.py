class Solution:
    import re
    def isPalindrome(self, s: str) -> bool:
        
        word=s.replace(" ","").lower()
        word = re.sub(r'[^a-zA-Z0-9]','',word)

        if len(word)<2:
            return True

        middle = len(word) // 2
        left = middle-1
        right = middle + (len(word)%2)

        while left>=0 and right<len(word):
            if word[left]==word[right]:
                left-=1
                right+=1
                continue
            else:
                return False

        return True
        
        