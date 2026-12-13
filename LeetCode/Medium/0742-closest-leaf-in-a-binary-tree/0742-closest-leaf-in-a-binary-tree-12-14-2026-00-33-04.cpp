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
public:
    int findClosestLeaf(TreeNode* root, int k) {
        start = nullptr;
        ancestors.clear();
        visited.clear();
        ans = -1;
        minDepth = INT_MAX;
        this->k = k;

        preprocess(nullptr, root);
        dfs(start, 0);

        return ans == -1 ? root->val : ans;
    }

private:
    int k, ans, minDepth;
    TreeNode* start;
    unordered_map<TreeNode*, TreeNode*> ancestors;
    unordered_set<TreeNode*> visited;

    void preprocess(TreeNode* parent, TreeNode* child) {
        if (!child) return;

        if (child->val == k) start = child;

        ancestors[child] = parent;
        preprocess(child, child->left);
        preprocess(child, child->right);
    }

    void dfs(TreeNode* node, int depth) {
        if (!node || visited.count(node)) return;
        visited.insert(node);

        if (!node->left && !node->right) {
            if (depth < minDepth) {
                minDepth = depth;
                ans = node->val;
            }
            return;
        }

        dfs(node->left, depth + 1);
        dfs(node->right, depth + 1);
        dfs(ancestors[node], depth + 1);
    }
};