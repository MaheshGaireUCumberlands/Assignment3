from typing import Any, Optional, List
from .universal_hash import UniversalHash

class Node:
    def __init__(self, key, value, nxt=None):
        self.key = key
        self.value = value
        self.next = nxt

class HashTableChaining:
    def __init__(self, capacity=101, hash_func=None):
        self.capacity = capacity
        self.size = 0
        self.buckets: List[Optional[Node]] = [None] * capacity
        self.hash = hash_func if hash_func is not None else UniversalHash(capacity)

    def _idx(self, key):
        return self.hash.hash(key) % self.capacity

    def insert(self, key, value):
        idx = self._idx(key)
        node = self.buckets[idx]
        # update if exists
        cur = node
        while cur:
            if cur.key == key:
                cur.value = value
                return
            cur = cur.next
        # insert at head
        new_node = Node(key, value, node)
        self.buckets[idx] = new_node
        self.size += 1
        # optional: resize if load factor too high
        if self.size / self.capacity > 0.75:
            self._resize(2 * self.capacity + 1)

    def search(self, key):
        idx = self._idx(key)
        cur = self.buckets[idx]
        while cur:
            if cur.key == key:
                return cur.value
            cur = cur.next
        return None

    def delete(self, key):
        idx = self._idx(key)
        cur = self.buckets[idx]
        prev = None
        while cur:
            if cur.key == key:
                if prev:
                    prev.next = cur.next
                else:
                    self.buckets[idx] = cur.next
                self.size -= 1
                return True
            prev = cur
            cur = cur.next
        return False

    def _resize(self, new_capacity):
        old_buckets = self.buckets
        self.capacity = new_capacity
        self.buckets = [None] * self.capacity
        self.size = 0
        self.hash = UniversalHash(self.capacity)
        for node in old_buckets:
            cur = node
            while cur:
                self.insert(cur.key, cur.value)
                cur = cur.next

if __name__ == "__main__":
    ht = HashTableChaining(11)
    for i in range(20):
        ht.insert(f"key{i}", i)
    print("Inserted 20 items. Size:", ht.size)
    print("Search key10:", ht.search("key10"))
    ht.delete("key10")
    print("After delete, search key10:", ht.search("key10"))
