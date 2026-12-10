class Solution:
    def timeRequiredToBuy(self, tickets: List[int], k: int) -> int:
        time=0
        for i in range(0,k): 
            if tickets[i]>0: 
                tickets[i] -= 1
                time+=1 
        time += 1
        for i in range(0,len(tickets)): 
            time+=min(tickets[i],tickets[k]-1)
        return time
        
            