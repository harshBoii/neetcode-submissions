from string import ascii_lowercase
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dic_1={}
        # dic_2={}
        # alphabet=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
        alphabet=ascii_lowercase
        for i in alphabet:
            dic_1[i]=0
            # dic_2[i]=0
        for i in range(0,len(s)):
            dic_1[s[i]]+=1
            dic_1[t[i]]-=1

        for i in alphabet:
            if dic_1[i]!=0:
                return False
        return True