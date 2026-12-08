class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        long long prefix = 0, suffix = accumulate(nums.begin(), nums.end(), 0LL);
        long long minDiff = std::numeric_limits<long long>::max();
        int ans = -1, n = nums.size(), prefixCnt = 0, suffixCnt = n;

        for (int i = 0; i < n; ++i) {
            prefix += nums[i];
            ++prefixCnt;
            suffix -= nums[i];
            --suffixCnt;

            long long prefixAvg = prefix / prefixCnt, suffixAvg = suffixCnt == 0? 0 : suffix / suffixCnt;
            long long diff = abs(prefixAvg - suffixAvg);
            if (minDiff > diff) {
                minDiff = diff;
                ans = i;
            }
        }

        return ans;
    }
};