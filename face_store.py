# face_store.py
import numpy as np

class Node:
    """Linked list node to store username and embeddings."""
    def __init__(self, username, embedding):
        self.username = username
        self.embeddings = [embedding]
        self.next = None


class FaceStore:
    """Custom DSA for storing face embeddings using hash table + chaining."""
    def __init__(self, size=50):
        self.size = size
        self.table = [None] * self.size  # array of linked lists

    def _hash(self, username):
        """Simple hash function for string keys."""
        return sum(ord(c) for c in username) % self.size

    def insert(self, username, embedding):
        """Insert an embedding for a given username."""
        index = self._hash(username)
        node = self.table[index]

        # Empty bucket → add directly
        if node is None:
            self.table[index] = Node(username, embedding)
            return

        # Traverse linked list in this bucket
        prev = None
        while node:
            if node.username == username:
                node.embeddings.append(embedding)
                return
            prev = node
            node = node.next

        # User not found → add new node at end
        prev.next = Node(username, embedding)

    def get_embeddings(self, username):
        """Retrieve embeddings for a user (hash map search)."""
        index = self._hash(username)
        node = self.table[index]
        while node:
            if node.username == username:
                return node.embeddings
            node = node.next
        return None

    def find_best_match(self, query_embedding, threshold=0.45):
        """Find user with smallest distance to query embedding."""
        best_user, best_dist = None, float("inf")
        for bucket in self.table:
            node = bucket
            while node:
                for emb in node.embeddings:
                    dist = np.linalg.norm(emb - query_embedding)
                    if dist < best_dist:
                        best_dist, best_user = dist, node.username
                node = node.next
        if best_dist < threshold:
            return best_user, best_dist
        return None, best_dist
