class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic={}
        tuple_list=[]
        op_arr=[]
        
        for num in nums:
            dic[num]=dic.get(num,0)+1
        
        tuple_list=list(dic.items())


        tuple_list=sorted(tuple_list,key= lambda x : x[1],reverse=True)
        return [i for i,j in tuple_list[:k]]




            

        