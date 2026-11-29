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
    TreeNode* findLCA(TreeNode* node, int p, int q) {
        if (!node || node -> val == p || node -> val == q) return node;

        TreeNode* left = findLCA(node -> left, p, q), *right = findLCA(node -> right, p, q);

        if (left && right) return node;
        return left? left : right;
    }

    int findDist(TreeNode* node, int target, int depth = 0) {
        if (!node) return -1;

        if (node -> val == target) return depth;

        int left = findDist(node -> left, target, depth + 1);
        if (left != -1) return left;
        return findDist(node -> right, target, depth + 1); 
    }

public:
    int findDistance(TreeNode* root, int p, int q) {
        TreeNode* LCA = findLCA(root, p, q);

        return findDist(LCA, p) + findDist(LCA, q);
    }
};