class Solution {
public:
    vector<int> successfulPairs(vector<int>& spells, vector<int>& potions, long long success) {
        sort(potions.begin(),potions.end()); 
        int n = potions.size();
        int j=0; 
        vector<int> res; 
        while(j<spells.size()){
            int ans=n; 
            int left=0, right = n; 
            while(left<right) { 
                int mid = left+(right-left)/2;
                if(1LL*spells[j]*potions[mid]>=success){
                    right = mid; 
                    ans = min(ans,mid); 
                }
                else left = mid+1; 
            }
            res.push_back(n-ans); 
            j++; 
        }
        return res; 
    }
};
