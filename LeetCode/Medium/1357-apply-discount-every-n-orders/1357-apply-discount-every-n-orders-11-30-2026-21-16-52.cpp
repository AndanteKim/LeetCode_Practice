class Cashier {
private:
    unordered_map<int, int> unitPrice;
    int discount, turn, count = 0;

public:
    Cashier(int n, int discount, vector<int>& products, vector<int>& prices) {
        for (int i = 0; i < products.size(); ++i) {
            unitPrice[products[i]] = prices[i];
        }
        this -> discount = discount;
        this -> turn = n;
    }
    
    double getBill(vector<int> product, vector<int> amount) {
        double total = 0.0;

        for (int i = 0; i < product.size(); ++i) {
            total += (double)(unitPrice[product[i]]) * amount[i];
        }

        ++this -> count;
        if (this -> count % this -> turn == 0) total *= (100.0 - this -> discount) / 100;
        return total;
    }
};

/**
 * Your Cashier object will be instantiated and called as such:
 * Cashier* obj = new Cashier(n, discount, products, prices);
 * double param_1 = obj->getBill(product,amount);
 */