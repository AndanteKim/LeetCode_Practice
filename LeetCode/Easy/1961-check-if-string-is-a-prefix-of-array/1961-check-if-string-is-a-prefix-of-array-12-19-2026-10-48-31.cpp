class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        int i = 0, n = s.size();

        for (const string word : words) {
            for (const char ch : word) {
                if (i < n && ch == s[i]) ++i;
                else return false;
            }

            if (i == n) return true;
        }

        return false;
    }
};