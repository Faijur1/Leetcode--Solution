class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.discount_multiplier = (100 - discount) / 100.0
        self.customer_count = 0
        # Map product ID -> price for O(1) lookup
        self.price_map = dict(zip(products, prices))

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        self.customer_count += 1
        
        # Calculate subtotal
        total = sum(self.price_map[p] * a for p, a in zip(product, amount))
        
        # Apply discount on every nth customer
        if self.customer_count % self.n == 0:
            total *= self.discount_multiplier
            
        return float(total)