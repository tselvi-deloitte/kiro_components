def sort_ascending(numbers):
    """
    Sort a list of numbers in ascending order.
    
    Args:
        numbers: List of integers or floats
        
    Returns:
        List of numbers sorted in ascending order
        
    Example:
        >>> sort_ascending([3, 1, 4, 1, 5, 9, 2, 6])
        [1, 1, 2, 3, 4, 5, 6, 9]
    """
    return sorted(numbers)


# Alternative implementations for different use cases:

def sort_ascending_inplace(numbers):
    """
    Sort a list in-place (modifies original list).
    More memory efficient for large lists.
    """
    numbers.sort()
    return numbers


def sort_ascending_bubble(numbers):
    """
    Bubble sort implementation - educational, O(n²) complexity.
    Not recommended for production use.
    """
    arr = numbers.copy()
    n = len(arr)
    
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    
    return arr


def sort_ascending_quick(numbers):
    """
    Quick sort implementation - O(n log n) average case.
    Good for large datasets.
    """
    if len(numbers) <= 1:
        return numbers
    
    pivot = numbers[len(numbers) // 2]
    left = [x for x in numbers if x < pivot]
    middle = [x for x in numbers if x == pivot]
    right = [x for x in numbers if x > pivot]
    
    return sort_ascending_quick(left) + middle + sort_ascending_quick(right)


# Test cases
if __name__ == "__main__":
    test_list = [3, 1, 4, 1, 5, 9, 2, 6]
    
    print("Original list:", test_list)
    print("Using sorted():", sort_ascending(test_list))
    print("Using sort():", sort_ascending_inplace(test_list.copy()))
    print("Using bubble sort:", sort_ascending_bubble(test_list))
    print("Using quick sort:", sort_ascending_quick(test_list))
