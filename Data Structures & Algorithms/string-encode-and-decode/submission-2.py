class Solution:

    def encode(self, strs: List[str]) -> str:
        cc=""
        for i in strs:
            cc=cc+"xoxo"+i
        return cc

    def decode(self, s: str) -> List[str]:
        op_arr=s.split("xoxo")
        return op_arr[1:]
