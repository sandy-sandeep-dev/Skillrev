# SkillRev Internship - Week 3 Day 4
# Topic - Trees, Recursion, Sorting Algorithms and Clean Code Introduction
# Day & Date - Thursday & 31-Dec-2026

LEARNING OBJECTIVES

Understand tree data structures.
Understand binary trees and binary search trees.
Learn recursion.
Understand sorting algorithms.
Understand the importance of clean and maintainable code.


TASKS

Study trees, recursion and sorting algorithms.
Understand binary tree traversal.
Practise recursive problem-solving.
Implement bubble sort and insertion sort.
Study the introductory sections of Ryan McDermott's Clean Code guide.
Understand meaningful naming conventions and reusable functions.


PRACTICAL EXERCISES

Write a recursive factorial program.
Generate Fibonacci numbers using recursion.
Implement bubble sort and insertion sort.
Take one previously written Python program and improve its variable names and function structure.


DELIVERABLES

Python programs demonstrating recursion.
Minimum two sorting algorithm implementations.
One improved Python program demonstrating clean coding practices.


# My work on this day

## 1. Deliverables -
Completed all assigned practical programs and organized screenshots of outputs in the respective folders.

## 2. DSA Topics Learned Today -

### 2.1 Tree Data Structure -
A Tree is a non-linear data structure used to store data in a hierarchical manner.
**Basic Terminology:**
1. **Node:** An individual element in a tree.
2. **Root:** The first or topmost node.
3. **Parent:** A node that has child nodes.
4. **Child:** A node connected below another node.
5. **Leaf:** A node that has no children.
6. **Subtree:** A smaller tree inside a tree.

### 2.2 Binary Tree -
A Binary Tree is a tree in which each node can have at most two children:
- Left child
- Right child

### 2.3 Tree Traversals -
Traversal means visiting every node in a tree.
1. **Inorder:** Left → Root → Right
2. **Preorder:** Root → Left → Right
3. **Postorder:** Left → Right → Root
Time complexity: O(n), where n is the number of nodes.

### 2.4 Binary Search Tree (BST) -
A Binary Search Tree is a special type of Binary Tree that follows these rules:
- Values smaller than the current node are placed on the left.
- Values greater than the current node are placed on the right.
- Duplicate values are ignored in our implementation.
**Example:**
For the values 50, 30, 70, 20, 40, 60, 80:
- Root = 50
- Left subtree contains smaller values.
- Right subtree contains larger values.
**Operations:**
- Insertion: Adds a new value in its correct position.
- Searching: Checks whether a value exists in the tree.
**Time Complexity:**
- Average insertion/search: O(log n)
- Worst-case insertion/search: O(n)
The complexity depends on the height and balance of the tree.

### 2.5 Recursion -
Recursion is a programming technique in which a function calls itself to solve a smaller version of a problem.
Every recursive function needs:
1. **Base Case:** Stops the recursion.
2. **Recursive Case:** Calls the same function with a smaller or simpler input.

### 2.6 Factorial Using Recursion -
Factorial of a positive integer n is the product of all positive integers from 1 to n.
Formula:
n! = n × (n - 1)!
Base case:
0! = 1
Example:
5! = 5 × 4 × 3 × 2 × 1 = 120
Time complexity: O(n).

### 2.7 Fibonacci Series Using Recursion -
The Fibonacci series is a sequence where each number is the sum of the previous two numbers.
Formula:
F(n) = F(n - 1) + F(n - 2)
Base cases:
- F(0) = 0
- F(1) = 1
Example:
0, 1, 1, 2, 3, 5, 8, 13
The simple recursive implementation has exponential time complexity, approximately O(2ⁿ).

### 2.8 Sorting Algorithms - 
Sorting means arranging data in a particular order, usually ascending or descending.

### 2.9 Bubble Sort -
Bubble Sort repeatedly compares adjacent elements and swaps them if they are in the wrong order.
**Working:**
1. Compare two adjacent elements.
2. Swap them if the left element is greater.
3. Continue through the list.
4. Repeat until the list is sorted.
Example:
`[5, 3, 8, 2]`
After sorting:
`[2, 3, 5, 8]`
Time complexity in our basic implementation:
- Best: O(n²)
- Average: O(n²)
- Worst: O(n²)
Space complexity: O(1).

### 2.10 Insertion Sort -
Insertion Sort builds a sorted portion of the list one element at a time.
**Working:**
1. Start with the second element.
2. Compare it with the elements before it.
3. Shift larger elements one position to the right.
4. Insert the current element in its correct position.
5. Repeat until the list is sorted.
Example:
`[5, 3, 8, 2]`
After sorting:
`[2, 3, 5, 8]`
Time complexity:
- Best: O(n)
- Average: O(n²)
- Worst: O(n²)
Space complexity: O(1).

### 2.11 Clean Code - 
Clean Code means writing code that is easy to read, understand, maintain and modify.
**Important Principles:**
- Use meaningful variable and function names.
- Keep functions small and focused on one task & avoid unnecessary repetition.
- Maintain proper indentation and formatting.
- Separate different responsibilities into functions.
- Use comments when they help explain complex logic.
- Use `if __name__ == "__main__":` to control program execution.
**Example:**
Instead of writing the entire student marks calculation in one block, divide it into functions such as:
- `calculate_average()`
- `check_result()`
- `main()`
This makes the program easier to test, reuse and maintain.


## 3. Errors and Debugging
No major errors occurred during implementation. We checked the recursive base conditions, corrected any 
logical issues during testing, and verified tree traversal, searching and sorting outputs using different 
inputs.


# Connect with Me

GitHub:
[sandy-sandeep-dev]: https://github.com/sandy-sandeep-dev