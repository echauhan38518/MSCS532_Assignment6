import time
from collections import deque
import random

# -----------------------------
# Array Operations
# -----------------------------
def benchmark_array(n, trials=10):
    insert_time, delete_time, access_time, traversal_time = 0, 0, 0, 0
    
    for _ in range(trials):
        arr = [i for i in range(n)]
        
        # Insertion at middle
        start = time.time()
        arr.insert(n//2, -1)
        insert_time += time.time() - start
        
        # Deletion at middle
        start = time.time()
        arr.pop(n//2)
        delete_time += time.time() - start
        
        # Access random element
        idx = random.randint(0, n-1)
        start = time.time()
        _ = arr[idx]
        access_time += time.time() - start
        
        # Traversal
        start = time.time()
        for item in arr:
            pass
        traversal_time += time.time() - start
        
    return insert_time/trials, delete_time/trials, access_time/trials, traversal_time/trials

# -----------------------------
# Matrix Operations
# -----------------------------
def benchmark_matrix(rows, cols, trials=10):
    insert_time, access_time, traversal_time = 0, 0, 0
    
    for _ in range(trials):
        matrix = [[i*j for j in range(cols)] for i in range(rows)]
        
        # Insert / overwrite element
        start = time.time()
        matrix[rows//2][cols//2] = -1
        insert_time += time.time() - start
        
        # Access random element
        r, c = random.randint(0, rows-1), random.randint(0, cols-1)
        start = time.time()
        _ = matrix[r][c]
        access_time += time.time() - start
        
        # Traversal
        start = time.time()
        for row in matrix:
            for val in row:
                pass
        traversal_time += time.time() - start
    
    return insert_time/trials, access_time/trials, traversal_time/trials

# -----------------------------
# Stack Operations (Array-based)
# -----------------------------
def benchmark_stack(n, trials=10):
    push_time, pop_time, traversal_time = 0, 0, 0
    
    for _ in range(trials):
        stack = [i for i in range(n)]
        
        # Push
        start = time.time()
        stack.append(-1)
        push_time += time.time() - start
        
        # Pop
        start = time.time()
        stack.pop()
        pop_time += time.time() - start
        
        # Traversal
        start = time.time()
        for item in stack:
            pass
        traversal_time += time.time() - start
    
    return push_time/trials, pop_time/trials, traversal_time/trials

# -----------------------------
# Queue Operations (Deque)
# -----------------------------
def benchmark_queue(n, trials=10):
    enqueue_time, dequeue_time, traversal_time = 0, 0, 0
    
    for _ in range(trials):
        queue = deque([i for i in range(n)])
        
        # Enqueue
        start = time.time()
        queue.append(-1)
        enqueue_time += time.time() - start
        
        # Dequeue
        start = time.time()
        queue.popleft()
        dequeue_time += time.time() - start
        
        # Traversal
        start = time.time()
        for item in queue:
            pass
        traversal_time += time.time() - start
    
    return enqueue_time/trials, dequeue_time/trials, traversal_time/trials

# -----------------------------
# Linked List Operations
# -----------------------------
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_head(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
    
    def insert_tail(self, value):
        node = Node(value)
        if not self.head:
            self.head = node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = node
    
    def delete_head(self):
        if self.head:
            self.head = self.head.next
    
    def delete_tail(self):
        if not self.head:
            return
        if not self.head.next:
            self.head = None
            return
        curr = self.head
        while curr.next.next:
            curr = curr.next
        curr.next = None
    
    def traverse(self):
        curr = self.head
        while curr:
            curr = curr.next

def benchmark_linked_list(n, trials=10):
    insert_time, delete_time, traversal_time = 0, 0, 0
    
    for _ in range(trials):
        ll = LinkedList()
        for i in range(n):
            ll.insert_tail(i)
        
        # Insert at head
        start = time.time()
        ll.insert_head(-1)
        insert_time += time.time() - start
        
        # Delete head
        start = time.time()
        ll.delete_head()
        delete_time += time.time() - start
        
        # Traversal
        start = time.time()
        ll.traverse()
        traversal_time += time.time() - start
    
    return insert_time/trials, delete_time/trials, traversal_time/trials

# -----------------------------
# Run Benchmarks
# -----------------------------
N = 10000  # Size of data structure

arr_results = benchmark_array(N)
matrix_results = benchmark_matrix(100, 100)  # 100x100 matrix
stack_results = benchmark_stack(N)
queue_results = benchmark_queue(N)
ll_results = benchmark_linked_list(N)

# Display Results
print("\nExecution Time (seconds) [Average over trials]:\n")
print(f"Array: Insert={arr_results[0]:.8f}, Delete={arr_results[1]:.8f}, Access={arr_results[2]:.8f}, Traversal={arr_results[3]:.8f}")
print(f"Matrix: Insert={matrix_results[0]:.8f}, Access={matrix_results[1]:.8f}, Traversal={matrix_results[2]:.8f}")
print(f"Stack: Push={stack_results[0]:.8f}, Pop={stack_results[1]:.8f}, Traversal={stack_results[2]:.8f}")
print(f"Queue: Enqueue={queue_results[0]:.8f}, Dequeue={queue_results[1]:.8f}, Traversal={queue_results[2]:.8f}")
print(f"Linked List: Insert={ll_results[0]:.8f}, Delete={ll_results[1]:.8f}, Traversal={ll_results[2]:.8f}")
