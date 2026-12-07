class Solution {
public:
    int minimumBuckets(string hamsters) {
        int i = 0, ans = 0;
        int n = hamsters.size();

        while (i < n) {
            if (hamsters[i] == 'H') {
                if (i < n && hamsters[i + 1] == '.') {
                    ++ans;
                    i += 2;
                }
                else if (i - 1 >= 0 && hamsters[i - 1] == '.') {
                    ++ans;
                }
                else return -1;
            }
            ++i;
        }

        return ans;
    }
};