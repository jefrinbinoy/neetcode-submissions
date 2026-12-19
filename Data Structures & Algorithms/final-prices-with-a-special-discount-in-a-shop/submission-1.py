class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        left,right = 0,1
        for left in range(len(prices)): 
            right=left+1
            while(right<len(prices)): 
                if(prices[right]<=prices[left]): 
                    prices[left]-=prices[right]
                    break
                right+=1
        return prices
