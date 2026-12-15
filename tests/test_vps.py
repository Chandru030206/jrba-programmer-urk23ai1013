import pytest

import algorithms


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


# ---- my own tests below ----


def test_binary_search_pdf_cases():
    items = [3, 8, 15, 21, 34, 55]
    assert algorithms.binary_search(items, 21) == 3
    assert algorithms.binary_search(items, 4) == -1
    assert algorithms.binary_search([], 5) == -1


def test_binary_search_boundaries():
    items = [3, 8, 15, 21, 34, 55]
    assert algorithms.binary_search(items, 3) == 0
    assert algorithms.binary_search(items, 55) == 5
    assert algorithms.binary_search([42], 42) == 0
    assert algorithms.binary_search([42], 99) == -1


def test_merge_sort_basic_and_immutable():
    original = [42, 7, 19, 7, 3, 25]
    result = algorithms.merge_sort(original)
    assert result == [3, 7, 7, 19, 25, 42]
    assert original == [42, 7, 19, 7, 3, 25]


def test_merge_sort_edge_cases():
    assert algorithms.merge_sort([]) == []
    assert algorithms.merge_sort([9]) == [9]
    assert algorithms.merge_sort([5, 5, 5]) == [5, 5, 5]


def test_merge_sort_stable_with_key():
    records = [
        ("VPS1003", "Karur"),
        ("VPS1001", "Madurai"),
        ("VPS1002", "Thanjavur"),
        ("VPS1011", "Madurai"),
        ("VPS1005", "Kumbakonam"),
    ]
    result = algorithms.merge_sort(records, key=lambda r: r[1])
    assert result == [
        ("VPS1003", "Karur"),
        ("VPS1005", "Kumbakonam"),
        ("VPS1001", "Madurai"),
        ("VPS1011", "Madurai"),
        ("VPS1002", "Thanjavur"),
    ]


def test_find_duplicates_pdf_and_edges():
    ids = ["VPS1002", "VPS1005", "VPS1002", "VPS1009", "VPS1005", "VPS1002", "VPS1001"]
    assert algorithms.find_duplicates(ids) == ["VPS1002", "VPS1005"]
    assert algorithms.find_duplicates([]) == []
    assert algorithms.find_duplicates(["VPS1001", "VPS1002"]) == []


def test_top_k_heaviest_pdf_ties_and_bounds():
    parcels = [
        ("VPS1001", 2.5),
        ("VPS1002", 0.8),
        ("VPS1003", 12),
        ("VPS1005", 4.2),
        ("VPS1008", 6.75),
        ("VPS1011", 9.1),
        ("VPS1012", 18.4),
        ("VPS1014", 2),
        ("VPS1016", 5),
        ("VPS1013", 12),
    ]
    assert algorithms.top_k_heaviest(parcels, 3) == ["VPS1012", "VPS1003", "VPS1013"]
    assert algorithms.top_k_heaviest(parcels, 0) == []
    assert algorithms.top_k_heaviest(parcels, -2) == []
    assert algorithms.top_k_heaviest([], 3) == []
    all_ids = algorithms.top_k_heaviest(parcels, 50)
    assert len(all_ids) == len(parcels)
    assert all_ids[:3] == ["VPS1012", "VPS1003", "VPS1013"]
    assert all_ids[-1] == "VPS1002"
