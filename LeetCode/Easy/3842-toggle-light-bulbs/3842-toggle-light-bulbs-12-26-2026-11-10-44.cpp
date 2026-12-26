class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        set<int> turnedOn;

        for (int bulb : bulbs) {
            if (turnedOn.contains(bulb)) turnedOn.erase(bulb);
            else turnedOn.insert(bulb);
        }

        return vector<int>(turnedOn.begin(), turnedOn.end());
    }
};