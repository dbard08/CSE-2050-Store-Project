import unittest
from bst import BSTNode
from priority_queue import HeapPriorityQueue, PriorityEntry
from store import Store
from product import Product
from customer import Customer


class TestBST(unittest.TestCase):
    """Tests basic BST methods like get, put, floor, ceil, and remove."""

    def test_get_and_missing_key(self):
        """Test finding an existing price and raising KeyError for a missing price."""
        root = BSTNode(50.0, ["Keyboard"])
        node = root.get(50.0)
        self.assertEqual(node.key, 50.0)
        self.assertEqual(node.value, ["Keyboard"])

        with self.assertRaises(KeyError):
            root.get(99.0)

    def test_put_and_duplicate_prices(self):
        """Test inserting new prices and adding multiple items to the same price."""
        root = BSTNode(50.0, ["Keyboard"])
        root = root.put(25.0, ["Mouse"])
        root = root.put(80.0, ["Headphones"])
        root = root.put(50.0, ["Mousepad"])

        self.assertEqual(root.get(25.0).value, ["Mouse"])
        self.assertEqual(root.get(80.0).value, ["Headphones"])
        self.assertEqual(root.get(50.0).value, ["Keyboard", "Mousepad"])

    def test_floor_and_ceil(self):
        """Test floor and ceil for exact, middle, and out-of-bounds prices."""
        root = BSTNode(50.0, ["Keyboard"])
        root = root.put(25.0, ["Mouse"])
        root = root.put(80.0, ["Headphones"])

        self.assertEqual(root.floor(50.0).key, 50.0)
        self.assertEqual(root.ceil(50.0).key, 50.0)

        self.assertEqual(root.floor(60.0).key, 50.0)
        self.assertEqual(root.ceil(60.0).key, 80.0)

        self.assertIsNone(root.floor(10.0))
        self.assertEqual(root.ceil(10.0).key, 25.0)
        self.assertEqual(root.floor(100.0).key, 80.0)
        self.assertIsNone(root.ceil(100.0))

    def test_remove_leaf(self):
        """Test removing a node with no children."""
        root = BSTNode(50.0, ["Keyboard"])
        root = root.put(25.0, ["Mouse"])
        root = root.put(80.0, ["Headphones"])

        root = root.remove(25.0)
        with self.assertRaises(KeyError):
            root.get(25.0)
        self.assertEqual(root.get(50.0).key, 50.0)
        self.assertEqual(root.get(80.0).key, 80.0)

    def test_remove_one_and_two_children(self):
        """Test removing a node with one child and a node with two children."""
        root = BSTNode(50.0, ["A"])
        root = root.put(25.0, ["B"])
        root = root.put(80.0, ["C"])
        root = root.put(100.0, ["D"])

        # remove 80 (has one child: 100)
        root = root.remove(80.0)
        with self.assertRaises(KeyError):
            root.get(80.0)
        self.assertEqual(root.get(100.0).key, 100.0)

        # remove 50 (has two children: 25 and 100)
        root = root.remove(50.0)
        with self.assertRaises(KeyError):
            root.get(50.0)
        self.assertEqual(root.get(25.0).key, 25.0)
        self.assertEqual(root.get(100.0).key, 100.0)


class TestRotations(unittest.TestCase):
    """Tests manual rotations and automatic rotations during put()."""

    def test_rotate_left_and_right(self):
        """Test rotate_left and rotate_right directly."""
        a = BSTNode(10.0, ["A"])
        b = BSTNode(20.0, ["B"])
        a.right = b

        new_root = a.rotate_left(None)
        self.assertEqual(new_root.key, 20.0)
        self.assertEqual(new_root.left.key, 10.0)

        back_root = new_root.rotate_right(None)
        self.assertEqual(back_root.key, 10.0)
        self.assertEqual(back_root.right.key, 20.0)

    def test_put_triggers_left_rotation(self):
        """Test inserting ascending keys triggers a left rotation and keeps all keys."""
        root = BSTNode(10.0, ["10"])
        root = root.put(20.0, ["20"])
        root = root.put(30.0, ["30"])
        root = root.put(40.0, ["40"])
        root = root.put(50.0, ["50"])

        self.assertEqual(root.get(10.0).key, 10.0)
        self.assertEqual(root.get(30.0).key, 30.0)
        self.assertEqual(root.get(50.0).key, 50.0)

    def test_put_triggers_right_rotation(self):
        """Test inserting descending keys triggers a right rotation and keeps all keys."""
        root = BSTNode(50.0, ["50"])
        root = root.put(40.0, ["40"])
        root = root.put(30.0, ["30"])
        root = root.put(20.0, ["20"])
        root = root.put(10.0, ["10"])

        self.assertEqual(root.get(10.0).key, 10.0)
        self.assertEqual(root.get(30.0).key, 30.0)
        self.assertEqual(root.get(50.0).key, 50.0)


class TestPriorityQueue(unittest.TestCase):
    """Tests HeapPriorityQueue and PriorityEntry."""

    def test_empty_priority_queue(self):
        """Test behavior when the priority queue is empty."""
        pq = HeapPriorityQueue()
        self.assertTrue(pq.is_empty())
        self.assertEqual(len(pq), 0)
        self.assertIsNone(pq.find_min())
        self.assertIsNone(pq.remove_min())

    def test_priority_order(self):
        """Test that priority 1 is removed before 2, and 2 before 3."""
        pq = HeapPriorityQueue()
        pq.insert("Order A", 3)
        pq.insert("Order B", 1)
        pq.insert("Order C", 2)

        self.assertEqual(len(pq), 3)
        self.assertFalse(pq.is_empty())
        self.assertEqual(pq.find_min(), "Order B")

        self.assertEqual(pq.remove_min(), "Order B")
        self.assertEqual(pq.remove_min(), "Order C")
        self.assertEqual(pq.remove_min(), "Order A")
        self.assertTrue(pq.is_empty())

    def test_duplicate_priority_fifo(self):
        """Test that equal priority items are removed in the order they were added."""
        pq = HeapPriorityQueue()
        pq.insert("First", 1)
        pq.insert("Second", 1)
        pq.insert("Third", 2)
        pq.insert("Fourth", 1)

        self.assertEqual(pq.remove_min(), "First")
        self.assertEqual(pq.remove_min(), "Second")
        self.assertEqual(pq.remove_min(), "Fourth")
        self.assertEqual(pq.remove_min(), "Third")

    def test_priority_entry_fields(self):
        """Test creating a PriorityEntry object."""
        entry = PriorityEntry("Order 1", 2)
        self.assertEqual(entry.item, "Order 1")
        self.assertEqual(entry.priority, 2)


class TestStore(unittest.TestCase):
    """Tests Store price lookups and priority order methods."""

    def test_store_price_queries(self):
        """Test finding products at or below/above a target price."""
        store = Store()
        store.add_product(Product("P100", "Mouse", 25.0))
        store.add_product(Product("P200", "Keyboard", 50.0))
        store.add_product(Product("P300", "Headphones", 80.0))

        self.assertEqual(store.find_product_at_or_below_price(60.0).get_id(), "P200")
        self.assertEqual(store.find_product_at_or_above_price(60.0).get_id(), "P300")
        self.assertIsNone(store.find_product_at_or_below_price(10.0))
        self.assertIsNone(store.find_product_at_or_above_price(100.0))

    def test_store_priority_order_processing(self):
        """Test processing rush orders by priority without double-processing them."""
        store = Store()
        p1 = Product("P100", "Mouse", 25.0)
        store.add_product(p1)

        c1 = Customer("C1", "Alice")
        c2 = Customer("C2", "Bob")
        c3 = Customer("C3", "Cara")
        store.add_customer(c1)
        store.add_customer(c2)
        store.add_customer(c3)

        c1.get_cart().add_item(p1)
        c2.get_cart().add_item(p1)
        c3.get_cart().add_item(p1)

        o1 = store.checkout("C1")
        o2 = store.checkout("C2")
        o3 = store.checkout("C3")

        self.assertTrue(store.add_priority_order(o1.get_id(), 3))
        self.assertTrue(store.add_priority_order(o2.get_id(), 1))
        self.assertTrue(store.add_priority_order(o3.get_id(), 1))

        self.assertEqual(store.process_priority_order().get_id(), o2.get_id())
        self.assertEqual(store.process_priority_order().get_id(), o3.get_id())
        self.assertEqual(store.process_priority_order().get_id(), o1.get_id())
        self.assertIsNone(store.process_priority_order())
        self.assertIsNone(store.process_next_order())

    def test_store_invalid_priority_or_order(self):
        """Test add_priority_order returns False for bad order IDs or priorities."""
        store = Store()
        p1 = Product("P100", "Mouse", 25.0)
        store.add_product(p1)

        c1 = Customer("C1", "Alice")
        store.add_customer(c1)
        c1.get_cart().add_item(p1)
        order = store.checkout("C1")

        self.assertFalse(store.add_priority_order("NO_SUCH_ORDER", 1))
        self.assertFalse(store.add_priority_order(order.get_id(), 0))
        self.assertFalse(store.add_priority_order(order.get_id(), 5))

    def test_store_m4_features_still_work(self):
        """Test that sorting, binary search, and recursive total from M4 still work."""
        store = Store()
        store.add_product(Product("P200", "Keyboard", 50.0))
        store.add_product(Product("P100", "Mouse", 25.0))

        store.merge_sort_products()
        found = store.binary_search_product("P100")
        self.assertIsNotNone(found)
        self.assertEqual(found.get_name(), "Mouse")
        self.assertEqual(store.recursive_catalog_total(), 75.0)


if __name__ == "__main__":
    unittest.main()
