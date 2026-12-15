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
