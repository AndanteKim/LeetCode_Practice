class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.unit_price = {pid:price for price, pid in zip(prices, products)}
        self.discount, self.turn = discount, n
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        total = 0
        for pid, quantity in zip(product, amount):
            total += self.unit_price[pid] * quantity
        
        self.count += 1
        if self.count % self.turn == 0:
            total *= (100 - self.discount) / 100
        
        return total

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)