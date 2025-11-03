import hashlib
import heapq
import threading
import time


class CacheNode:
    def __init__(self, id, port):
        self.id = id
        self.port = port

        self.storage_class = None
        self.ttl_manager = None

        self.metrics = None
        self.eviction_policy = None


class CacheStorage:
    def __init__(self, initial_capacity=1024):
        self.capacity = initial_capacity
        self.size = 0
        self.miss_count = 0
        self.hit_count = 0
        self.buckets = [[] for _ in range(initial_capacity)]
        self.bucket_locks = [threading.RLock() for _ in range(initial_capacity)]

        self.rehash_lock = threading.RLock()

    def _hash(self, key):
        return hash(key) % self.capacity

    def get_key(self, key):
        """
        :return the key value pair if available
        :param key:
        :return:
        """
        bucket_index = self._hash(key)

        with self.bucket_locks[bucket_index]:
            bucket = self.buckets[bucket_index]
            for k, v, exp in bucket:
                if k == key:
                    if exp and exp > time.time():
                        bucket.remove((k, v, exp))
                        self.size -= 1
                        self.miss_count += 1
                        return "key is expired"
                    self.hit_count += 1
                    return v
                self.miss_count += 1
                return "key not found"
            return None

    def set_key(self, key, val, ttl=None):
        """
        set the key if not present else update it
        :param ttl:
        :param key:
        :param val:
        :return:
        """
        bucket_index = self._hash(key)
        exp = ttl + time.time() if ttl else None
        with self.bucket_locks[bucket_index]:
            bucket = self.buckets[bucket_index]
            for i, (k, v, expiry) in bucket:
                if k == key:
                    bucket[i] = (key, val, exp)
                    return
            bucket.append((key, val, exp))
            self.size += 1

        if self.size > 0.75 * self.capacity:
            self.rehash()

    def rehash(self):
        return

    def delete_with_update(self, key) -> bool:
        bucket_index = self._hash(key)
        with self.bucket_locks[bucket_index]:
            bucket = self.buckets[bucket_index]
            for k, v, exp in bucket:
                if k == key:
                    bucket.remove((k, v, exp))
                    self.size -= 1
                    return True
            return False

    def get_stats(self):
        return {
            'size': self.size,
            'hits': self.hit_count,
            'miss': self.miss_count
        }


class TTLManager:
    def __init__(self, cache_storage):
        self.cache_storage = cache_storage
        self.expiry_heap = []
        self.running = True
        self.lock = threading.RLock()

        # background expiry thread
        self.expiry_thread = threading.Thread(target=self._expiry_worker, daemon=True)
        self.expiry_thread.start()

        print("ttl manager started")

    def add_expiry(self, key, ttl):
        """
        :param key:
        :param ttl:
        :return:
        """
        exp = time.time() + ttl
        with self.lock:
            heapq.heappush(self.expiry_heap, (exp, key))

    def _expiry_worker(self):
        while self.running:
            current_time = time.time()
            expired_items = []

            with self.lock:
                while self.expiry_heap and self.expiry_heap[0][0] < current_time:
                    _, key = heapq.heappop(self.expiry_heap)
                    expired_items.append(key)

                # remove expired keys from cache
                for key in expired_items:
                    self.cache_storage.delete_with_update(key)

            time.sleep(2)


class ConsistentHashing:
    def __init__(self, virtual_nodes=100):
        self.virtual_nodes = virtual_nodes
        self.node_map = {}
        self.nodes = set()
        self.sorted_hash = []

    @staticmethod
    def _hash(key: str) -> int:
        """Hash function for the ring."""
        return int(hashlib.md5(key.encode()).hexdigest(), 16)

    def add_node(self, node_id):
        if node_id in self.nodes:
            return

        self.nodes.add(node_id)

        for i in range(self.virtual_nodes):
            virtual_key = f"{node_id}{i}"
            hashed_value = self._hash(virtual_key)
            self.node_map[hashed_value] = node_id
            self.sorted_hash.append(hashed_value)

        self.sorted_hash.sort()

    def remove_node(self):
        """
        just like we are adding the node
        :return:
        """
