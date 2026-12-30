from collections import deque

queue = deque()
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue:", queue)
print("Front element:", queue[0])
print("Rear element:", queue[-1])
print("Removed element:", queue.popleft())
print("Updated queue:", queue)
print("Is queue empty?", len(queue) == 0)

