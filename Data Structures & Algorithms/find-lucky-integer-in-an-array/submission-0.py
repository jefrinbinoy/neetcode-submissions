class Solution:
    def findLucky(self, arr: List[int]) -> int:
        ctr=Counter(arr)
        maxl=0
        for key,val in ctr.items(): 
            if key == val:
                maxl = max(maxl,val)
        if(maxl==0): 
            return -1
        return maxl