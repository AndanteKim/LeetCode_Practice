typedef long long ll;

class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        int n = nums.size();
        ll ans = 0;
        stack<int> st;

        // Find min
        for (int right = 0; right <= n; ++right) {
            while (!st.empty() && (right == n || nums[st.top()] >= nums[right])) {
                int mid = st.top();
                st.pop();
                int left = st.empty()? -1 : st.top();
                ans -= (ll)(right - mid) * (mid - left) * nums[mid];
            }

            st.push(right);
        }

        while (!st.empty()) st.pop();
        // Find max
        for (int right = 0; right <= n; ++right) {
            while (!st.empty() && (right == n || nums[st.top()] <= nums[right])) {
                int mid = st.top();
                st.pop();
                int left = st.empty()? -1 : st.top();
                ans += (ll)(right - mid) * (mid - left) * nums[mid];
            }

            st.push(right);
        }

        return ans;
    }
};