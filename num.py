import sys

# num.py
def bubble_sort(arr, reverse=False):
    """In-place bubble sort. Returns the same list."""
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if (arr[j] > arr[j + 1] and not reverse) or (arr[j] < arr[j + 1] and reverse):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

if __name__ == "__main__":

    if len(sys.argv) > 1:
        try:
            nums = [float(x) for x in sys.argv[1:]]
        except ValueError:
            nums = sys.argv[1:]
        print("Before:", nums)
        bubble_sort(nums)
        print("After :", nums)
    else:
        sample = [64, 34, 25, 12, 22, 11, 90]
        print("Before:", sample)
        bubble_sort(sample)
        print("After :", sample)