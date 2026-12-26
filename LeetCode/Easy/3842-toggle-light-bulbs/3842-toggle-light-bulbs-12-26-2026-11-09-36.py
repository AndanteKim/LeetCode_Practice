class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        turned_on = set()

        for bulb in bulbs:
            if bulb in turned_on:
                turned_on.remove(bulb)
            else:
                turned_on.add(bulb)

        return sorted(list(turned_on))