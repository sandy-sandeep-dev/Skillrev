from collections import deque

customers = deque()
customers.append("Rahul")
customers.append("Priya")
customers.append("Arjun")

print("Waiting customers:", list(customers))

while customers:
    customer = customers.popleft()

    print("Serving:", customer)
    print("Remaining customers:", list(customers))

print("All customers have been served.")