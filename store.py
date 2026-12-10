from order import Order
from order_queue import OrderQueue
from hash_mapping import HashMapping
from bst import BSTNode
from priority_queue import HeapPriorityQueue
from algorithms import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    binary_search,
    recursive_total_price,
    fewest_coins,
    merge_sort,
    quick_sort,
    quick_select,
)

''' i have started to put a lot of comments down 
for each line of code in a way of review for the upcoming final exam, 
im sorry in advance T_T, I will try to make it clean when uploading it here - Noah
'''

class Store:
    """Manages store products, customers, orders, price BST, and priority queue."""

    def __init__(self):
        """Initialize M4 collections along with the price BST and priority queue."""
        self.products = []
        self.customers = []
        self.orders = []
        self.order_queue = OrderQueue()
        self.order_history = []
        self.product_mapping = HashMapping(size=2)  # fast lookup by product id
        self.price_bst = None  # starts empty until a product is added
        self.priority_queue = HeapPriorityQueue()  # min-heap for rush orders
        self._rush_order_ids = set()  # track rush orders so they skip normal queue

    def add_product(self, product):
        """Add a product to the store, hash map, and price BST."""
        if self.find_product(product.get_id()) is not None:
            return False

        self.products.append(product)
        self.product_mapping.put(product.get_id(), product)

        # put price in BST and store a list of products at that price
        price = product.get_price()
        if self.price_bst is None:
            self.price_bst = BSTNode(price, [product])
        else:
            self.price_bst = self.price_bst.put(price, [product])

        return True

    def find_product(self, product_id):
        """Find a product by ID using the hash map."""
        try:
            return self.product_mapping.get(product_id)
        except KeyError:
            return None

    def find_product_at_or_below_price(self, price):
        """Return the first product with the highest price <= given price, or None."""
        if self.price_bst is None:
            return None

        node = self.price_bst.floor(price)
        if node is None or len(node.value) == 0:
            return None

        return node.value[0]

    def find_product_at_or_above_price(self, price):
        """Return the first product with the lowest price >= given price, or None."""
        if self.price_bst is None:
            return None

        node = self.price_bst.ceil(price)
        if node is None or len(node.value) == 0:
            return None

        return node.value[0]

    def add_customer(self, customer):
        """Add a customer if their ID is not already in the store."""
        if self.find_customer(customer.get_id()) is not None:
            return False

        self.customers.append(customer)
        return True

    def find_customer(self, customer_id):
        """Find a customer by ID."""
        for customer in self.customers:
            if customer.get_id() == customer_id:
                return customer

        return None

    def checkout(self, customer_id):
        """Create a new order from a customer's cart and add it to the order queue."""
        customer = self.find_customer(customer_id)

        if customer is None:
            return None

        cart = customer.get_cart()

        if cart.is_empty():
            return None

        order_id = "O" + str(len(self.orders) + 1)
        order = Order(order_id, customer, cart.get_items())

        self.orders.append(order)
        self.order_queue.enqueue(order)
        cart.items.clear()

        return order

    def add_priority_order(self, order_id, priority):
        """Place an existing order into the priority queue with priority 1, 2, or 3."""
        if priority not in (1, 2, 3):  # 1 = Overnight, 2 = Expedited, 3 = Standard
            return False

        order = self.find_order(order_id)
        if order is None:
            return False

        # avoid putting the exact same rush order in twice
        if order_id in self._rush_order_ids:
            return False

        self.priority_queue.insert(order, priority)
        self._rush_order_ids.add(order_id)
        return True

    def process_priority_order(self):
        """Remove and return the highest-priority rush order, or None if empty."""
        order = self.priority_queue.remove_min()
        if order is None:
            return None

        self._rush_order_ids.discard(order.get_id())
        order.set_status("PROCESSING")
        self.order_history.insert(0, order)
        return order

    def process_next_order(self):
        """Process the next ordinary order from the FIFO queue."""
        while not self.order_queue.is_empty():
            order = self.order_queue.dequeue()
            if order is None:
                return None

            # rush orders are handled through process_priority_order instead
            if order.get_id() in self._rush_order_ids:
                continue

            order.set_status("PROCESSING")
            self.order_history.insert(0, order)
            return order

        return None

    def get_orders(self):
        """Return all orders placed in the store."""
        return self.orders

    def find_order(self, order_id):
        """Find an order by its ID."""
        for order in self.orders:
            if order.get_id() == order_id:
                return order

        return None

    def get_order_history(self):
        """Return the list of processed orders."""
        return self.order_history

    def bubble_sort_products(self):
        """Sort store products in place by ID using bubble sort."""
        bubble_sort(self.products)

    def selection_sort_products(self):
        """Sort store products in place by ID using selection sort."""
        selection_sort(self.products)

    def insertion_sort_products(self):
        """Sort store products in place by ID using insertion sort."""
        insertion_sort(self.products)

    def binary_search_product(self, product_id):
        """Search for a product by ID using binary search on sorted products."""
        index = binary_search(self.products, product_id)
        if index == -1:
            return None
        return self.products[index]

    def recursive_catalog_total(self):
        """Calculate total price of all products recursively."""
        return recursive_total_price(self.products)

    def calculate_change(self, coins, amount):
        """Find the fewest coins needed to make the given amount."""
        return fewest_coins(coins, amount)

    def merge_sort_products(self):
        """Sort store products in place by ID using merge sort."""
        merge_sort(self.products)

    def quick_sort_products(self):
        """Sort store products in place by ID using quick sort."""
        quick_sort(self.products)

    def quick_select_product(self, k):
        """Return the k-th smallest product by ID without fully sorting."""
        return quick_select(self.products, k)


store = Store
