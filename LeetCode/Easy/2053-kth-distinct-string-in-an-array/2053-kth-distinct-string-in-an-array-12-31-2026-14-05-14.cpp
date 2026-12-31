class Solution {
public:
    string kthDistinct(vector<string>& arr, int k) {
        unordered_map<string, int> counter;

        for (string& s : arr) ++counter[s];

        for (int i = 0; i < arr.size(); ++i) {
            if (counter[arr[i]] == 1) --k;
            if (k == 0) return arr[i];
        }

        return "";
    }
};