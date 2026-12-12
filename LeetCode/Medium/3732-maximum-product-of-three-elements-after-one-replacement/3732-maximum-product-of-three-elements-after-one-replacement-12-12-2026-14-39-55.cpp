class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        long long mx = 0, mx2 = 0;
        
        for (int num : nums) {
            num = abs(num);
            if (num > mx) {
                mx2 = mx;
                mx = num;
            }
            else if (num > mx2) {
                mx2 = num;
            }
        }

        return mx * mx2 * 100000;
    }
};