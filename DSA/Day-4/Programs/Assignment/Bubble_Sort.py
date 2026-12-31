def bubble_sort(numbers):
    size = len(numbers)
    for i in range(size):
        for j in range(0, size - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
print("Original List:", numbers)
sorted_numbers = bubble_sort(numbers)
print("Sorted List:", sorted_numbers)