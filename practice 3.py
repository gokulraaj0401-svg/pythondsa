# Binary Search in Python

def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1

# Input
arr = list(map(int, input("Enter sorted numbers: ").split()))
key = int(input("Enter number to search: "))

# Function Call
result = binary_search(arr, key)

# Output
if result != -1:
    print("Element found at index", result)
else:
    print("Element not found")



def search_insert(nums, target):
    low = 0
    high = len(nums) - 1

    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return low

# Input
nums = list(map(int, input("Enter sorted numbers: ").split()))
target = int(input("Enter target: "))

# Output
print("Insert Position:", search_insert(nums, target))


def search_rotated(nums, target):
    low = 0
    high = len(nums) - 1

    while low <= high:
        mid = (low + high) // 2

        if nums[mid] == target:
            return mid

        # Left half is sorted
        if nums[low] <= nums[mid]:
            if nums[low] <= target < nums[mid]:
                high = mid - 1
            else:
                low = mid + 1

        # Right half is sorted
        else:
            if nums[mid] < target <= nums[high]:
                low = mid + 1
            else:
                high = mid - 1

    return -1

# Input
nums = list(map(int, input("Enter rotated sorted array: ").split()))
target = int(input("Enter target: "))

# Output
result = search_rotated(nums, target)

if result != -1:
    print("Element found at index", result)
else:
    print("Element not found")