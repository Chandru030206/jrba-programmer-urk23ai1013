# algorithms.py - Core algorithms for Vaigai Parcel Service
import heapq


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


# AI-assisted (Gemini) - pending student review
def _merge(left, right, key):
    """Merge two sorted lists stably using an optional key function."""
    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        left_key = left[i] if key is None else key(left[i])
        right_key = right[j] if key is None else key(right[j])
        if left_key <= right_key:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    if i < len(left):
        merged.extend(left[i:])
    if j < len(right):
        merged.extend(right[j:])
    return merged


# AI-assisted (Gemini) - pending student review
def merge_sort(items, key=None):
    """Return a new stably sorted list using merge sort and optional key."""
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid], key=key)
    right = merge_sort(items[mid:], key=key)
    return _merge(left, right, key)


# AI-assisted (Gemini) - pending student review
def find_duplicates(ids):
    """Return sorted unique IDs that appear more than once in ids."""
    seen = set()
    duplicates = set()
    for item_id in ids:
        if item_id in seen:
            duplicates.add(item_id)
        else:
            seen.add(item_id)
    return sorted(duplicates)


# AI-assisted (Gemini) - pending student review
def top_k_heaviest(parcels, k):
    """Return IDs of the k heaviest parcels ordered by weight desc then ID asc."""
    if k <= 0 or not parcels:
        return []

    heap = [(-weight, parcel_id) for parcel_id, weight in parcels]
    heapq.heapify(heap)
    count = min(k, len(heap))
    return [heapq.heappop(heap)[1] for _ in range(count)]
