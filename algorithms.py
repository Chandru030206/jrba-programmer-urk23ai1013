# algorithms.py - Core algorithms for Vaigai Parcel Service


# AI-assisted (Gemini), checked by me
def binary_search(sorted_items, target):
    """Return the index of target in a sorted list, or -1 if not found."""
    low = 0
    high = len(sorted_items) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = sorted_items[mid]
        if guess == target:
            return mid
        if guess < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1
