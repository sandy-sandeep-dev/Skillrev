def insertion_sort(numbers):
    for i in range(1, len(numbers)):
        current_value = numbers[i]
        j = i - 1
        while j >= 0 and numbers[j] > current_value:
            numbers[j + 1] = numbers[j]
            j -= 1
        numbers[j + 1] = current_value
    return numbers

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
print("Original List:", numbers)
sorted_numbers = insertion_sort(numbers)
print("Sorted List:", sorted_numbers)