/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
private:
    int n;

    pair<int, int> getNum(string& s, int i) {
        bool isNeg = false;

        if (s[i] == '-') {
            isNeg = true;
            ++i;
        }

        int val = 0;
        while (i < n && isdigit(s[i])) {
            val = val * 10 + (s[i++] - '0');
        }

        return {isNeg? -val : val, i};
    } 

    pair<TreeNode*, int> dfs(string& s, int i) {
        if (i >= n) return make_pair(nullptr, i);

        auto [val, curr] = getNum(s, i);
        TreeNode* node = new TreeNode(val);

        // left child
        if (curr < n && s[curr] == '(') {
            auto [child, nxt] = dfs(s, curr + 1);
            node -> left = child;
            curr = nxt;
        }

        if (curr < n && s[curr] == '(') {
            auto [child, nxt] = dfs(s, curr + 1);
            node -> right = child;
            curr = nxt;
        }

        if (curr < n && s[curr] == ')') ++curr;
        return {node, curr};
    }

public:
    TreeNode* str2tree(string s) {
        this -> n = s.size();
        return dfs(s, 0).first;
    }
};