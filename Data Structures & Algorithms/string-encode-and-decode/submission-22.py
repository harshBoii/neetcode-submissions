class Solution:

    def encode(self, strs: List[str]) -> str:
        cc=""
        for i in strs:
            cc=cc+str(len(i))+"#"+i
        return cc

    def decode(self, s: str) -> List[str]:
        op_arr=[]
        i=0
        to_move=""
        while i in range(len(s)):
            if s[i] == "#":
                word_start_idx=i+1
                op_arr.append(s[word_start_idx:word_start_idx+int(to_move)])
                i=word_start_idx+int(to_move)
                to_move=""
            else :
                to_move+=str(s[i])
                i+=1
        # print(s)
        return op_arr

