class Solution {
public:
    int secondHighest(string s) {
        int first = -1, second = first;

        for (char& c : s) {
            if (isdigit(c)) {
                int n = c - 48;

                if (n > first) {
                    second = first;
                    first = n;
                }
                else if (first > n && n > second) second = n;
            }
        }

        return second;
    }
};