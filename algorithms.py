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


# AI-assisted (Gemini) - pending student review
def build_graph(rows):
    """Build a bidirectional adjacency dict from (town_a, town_b, km) rows."""
    graph = {}
    for town_a, town_b, km in rows:
        graph.setdefault(town_a, {})[town_b] = km
        graph.setdefault(town_b, {})[town_a] = km
    return graph


# AI-assisted (Gemini) - pending student review
def shortest_route(graph, start, end):
    """Find the shortest route (total_km, path) between start and end using Dijkstra."""
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")
    if end not in graph:
        raise ValueError(f"Unknown town: {end}")
    if start == end:
        return (0, [start])

    distances = {start: 0}
    previous = {}
    heap = [(0, start)]

    while heap:
        current_dist, town = heapq.heappop(heap)
        if current_dist > distances.get(town, float("inf")):
            continue
        if town == end:
            break

        for neighbour, weight in graph[town].items():
            new_dist = current_dist + weight
            if new_dist < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_dist
                previous[neighbour] = town
                heapq.heappush(heap, (new_dist, neighbour))

    if end not in distances:
        return (None, [])

    path = []
    node = end
    while node is not None:
        path.append(node)
        node = previous.get(node)
    path.reverse()
    return (distances[end], path)
