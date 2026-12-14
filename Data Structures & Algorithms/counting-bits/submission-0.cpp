class Solution {
public:
    vector<int> countBits(int n) {
        vector<int> res;
        res.push_back(0);
        for (int i = 1; i <= n; i++) {
            int k = i;
            int currcount = 0;
            while (k!=0) {
                k = k&(k-1);
                currcount++;
            }
            res.push_back(currcount);
        }
        return res;
    }
};
