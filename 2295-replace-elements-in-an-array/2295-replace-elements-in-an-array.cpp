class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        unordered_map<int, int> numToIdx;
        for (int i = 0; i < nums.size(); ++i) numToIdx[nums[i]] = i;

        vector<int> ans(nums.begin(), nums.end());
        for (const auto& oper : operations) {
            ans[numToIdx[oper[0]]] = oper[1];
            numToIdx[oper[1]] = numToIdx[oper[0]];
            numToIdx.erase(oper[0]);
        }

        return ans;
    }
};