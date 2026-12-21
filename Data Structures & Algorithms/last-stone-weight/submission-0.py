class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        while len(stones)>1:
            n = len(stones)
            stones.sort()
            ls=stones[n-1]  
            ss=stones[n-2]
            if ls==ss: 
                stones.pop()
                stones.pop() 
            if ls != ss:
                stones.pop()
                stones.pop() 
                stones.append(ls - ss)
                
        if stones: 
            return stones[0] 
        else: 
            return 0