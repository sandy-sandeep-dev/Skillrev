stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print("Stack:", stack)

print("Top element:", stack[-1])

print("Removed element:", stack.pop())

print("Updated stack:", stack)

print("Is stack empty?", len(stack) == 0)