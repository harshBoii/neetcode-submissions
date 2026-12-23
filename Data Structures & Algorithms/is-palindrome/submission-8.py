class Solution:
    import re
    def isPalindrome(self, s: str) -> bool:
        word=s.replace(" ","").lower()
        word = re.sub(r'[^a-zA-Z0-9]','',word)
        
        if len(word)<2:
            return True

        if len(word)%2 == 0 :
            middle=int(len(word)/2)
            left=middle - 1
            right=middle
        else:
            middle=int((len(word)-1)/2)
            left=middle - 1
            right=middle + 1


        while left>=0 and right<len(word):
            if word[left]==word[right]:
                left-=1
                right+=1
                continue
            else:
                print (word,word[left],word[right],left,right,middle,len(word))
                return False

        return True
        
        