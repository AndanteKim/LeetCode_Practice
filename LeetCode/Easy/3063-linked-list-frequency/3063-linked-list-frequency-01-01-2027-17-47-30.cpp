/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* frequenciesOfElements(ListNode* head) {
        unordered_map<int, int> count;
        ListNode* curr = head;

        while (curr) {
            count[curr -> val] = count[curr -> val] + 1;
            curr = curr -> next;
        }

        ListNode* sentinel = new ListNode();
        ListNode* prev = sentinel;
        curr = prev -> next;

        for (auto& [_, freq] : count) {
            curr = new ListNode(freq);
            prev -> next = curr;
            prev = curr;
            curr = curr -> next;
        }

        return sentinel -> next;
    }
};