class Solution:
    def maxDifference(self, s: str) -> int:
        ctr = Counter(s)
        val = list(ctr.values())
        currEven = float('inf')
        currOdd = 0
        for i in range(len(val)): 
            if(val[i]%2==0):
                currEven = min(val[i],currEven)
            else: 
                currOdd = max(val[i],currOdd)
        return currOdd - currEven