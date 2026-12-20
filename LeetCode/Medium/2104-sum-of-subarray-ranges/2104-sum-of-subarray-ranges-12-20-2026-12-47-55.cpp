typedef long long ll;

class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        int n = nums.size();
        ll ans = 0;

        for (int left = 0; left < n; ++left) {
            int mn = std::numeric_limits<int>::max(), mx = std::numeric_limits<int>::min();

            for (int right = left; right < n; ++right) {
                mx = max(mx, nums[right]);
                mn = min(mn, nums[right]);
                ans += (ll)mx - mn;
            }
        }

        return ans;
    }
};