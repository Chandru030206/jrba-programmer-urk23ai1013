import pytest

import algorithms
import models


def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    assert p.charge() == 100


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


def _load_test_graph():
    import csv
    with open("data/roads.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = [(r["from"], r["to"], int(r["km"])) for r in reader]
    return algorithms.build_graph(rows)


def test_build_graph_bidirectional_and_disconnected():
    graph = algorithms.build_graph([("A", "B", 10), ("C", "D", 5)])
    assert graph == {"A": {"B": 10}, "B": {"A": 10}, "C": {"D": 5}, "D": {"C": 5}}


@pytest.mark.parametrize(
    "start,end,expected",
    [
        ("Tiruchirappalli", "Madurai", (165, ["Tiruchirappalli", "Dindigul", "Madurai"])),
        ("Tiruchirappalli", "Kumbakonam", (98, ["Tiruchirappalli", "Thanjavur", "Kumbakonam"])),
        ("Karur", "Kumbakonam", (178, ["Karur", "Tiruchirappalli", "Thanjavur", "Kumbakonam"])),
        ("Madurai", "Ariyalur", (260, ["Madurai", "Dindigul", "Tiruchirappalli", "Perambalur", "Ariyalur"])),
        ("Tiruchirappalli", "Rameswaram", (None, [])),
        ("Madurai", "Madurai", (0, ["Madurai"])),
    ],
)
def test_shortest_route_official_cases(start, end, expected):
    graph = _load_test_graph()
    assert algorithms.shortest_route(graph, start, end) == expected


def test_shortest_route_unknown_town_raises():
    graph = _load_test_graph()
    with pytest.raises(ValueError, match="Unknown town: Trichy"):
        algorithms.shortest_route(graph, "Trichy", "Madurai")
    with pytest.raises(ValueError, match="Unknown town: Trichy"):
        algorithms.shortest_route(graph, "Madurai", "Trichy")


@pytest.mark.parametrize(
    "bad_id",
    ["VPS12", "VP1010", "VPS12345", "vps1001", "ABC1001", 1001, "VPS100a"],
)
def test_parcel_rejects_invalid_ids(bad_id):
    with pytest.raises(ValueError):
        models.Parcel(bad_id, "Sri Ganesh Stores", "Madurai", 2.5)


@pytest.mark.parametrize(
    "bad_weight",
    [0, -2, 30.5, True, False, "5", float("nan"), float("inf"), None],
)
def test_parcel_rejects_invalid_weights(bad_weight):
    with pytest.raises(ValueError):
        models.Parcel("VPS1001", "Sri Ganesh Stores", "Madurai", bad_weight)


@pytest.mark.parametrize("bad_text", ["", "   ", None])
def test_parcel_rejects_empty_sender_or_destination(bad_text):
    with pytest.raises(ValueError):
        models.Parcel("VPS1001", bad_text, "Madurai", 2.0)
    with pytest.raises(ValueError):
        models.Parcel("VPS1001", "Sri Ganesh Stores", bad_text, 2.0)


def test_parcel_billable_kg_and_initial_state():
    p = models.Parcel("VPS1001", "  Sri Ganesh Stores ", " Madurai ", 0.4)
    assert p.sender == "Sri Ganesh Stores"
    assert p.destination == "Madurai"
    assert p.billable_kg() == 1
    assert p.status == "BOOKED"
    assert p.history == ["BOOKED"]
    assert models.Parcel("VPS1002", "A", "B", 2.5).billable_kg() == 3
    assert models.Parcel("VPS1003", "A", "B", 30).billable_kg() == 30


def test_parcel_subclass_charges_inheritance_and_repr():
    std = models.StandardParcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5)
    exp = models.ExpressParcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8)
    frag = models.FragileParcel("VPS1003", "Arul Pharma", "Karur", 12)
    max_std = models.StandardParcel("VPS1001", "A", "B", 30)

    assert std.charge() == 100
    assert exp.charge() == 90
    assert frag.charge() == 305
    assert max_std.charge() == 640
    assert isinstance(frag, models.StandardParcel)
    assert repr(std) == "StandardParcel('VPS1001', 'Madurai', 2.5 kg, BOOKED)"
    assert std.to_dict() == {
        "parcel_id": "VPS1001",
        "sender": "Sri Ganesh Stores",
        "destination": "Madurai",
        "service": "standard",
        "weight_kg": 2.5,
        "charge": 100,
    }


def test_parcel_status_advance_and_history():
    p = models.StandardParcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5)
    p.advance()
    p.advance()
    p.advance()
    assert p.status == "DELIVERED"
    assert p.history == ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "DELIVERED"]
    with pytest.raises(models.InvalidStatusError):
        p.advance()
    with pytest.raises(models.InvalidStatusError):
        p.mark_returned()


def test_parcel_mark_returned_transitions():
    booked = models.StandardParcel("VPS1001", "A", "B", 1.0)
    with pytest.raises(models.InvalidStatusError):
        booked.mark_returned()

    in_transit = models.ExpressParcel("VPS1002", "A", "B", 0.8)
    in_transit.advance()
    in_transit.mark_returned()
    assert in_transit.status == "RETURNED"
    assert in_transit.history == ["BOOKED", "IN_TRANSIT", "RETURNED"]
    with pytest.raises(models.InvalidStatusError):
        in_transit.advance()
    with pytest.raises(models.InvalidStatusError):
        in_transit.mark_returned()

    out_for_delivery = models.FragileParcel("VPS1003", "A", "B", 2.0)
    out_for_delivery.advance()
    out_for_delivery.advance()
    out_for_delivery.mark_returned()
    assert out_for_delivery.history == ["BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "RETURNED"]


def test_make_parcel_normalization_and_unknown_service():
    p1 = models.make_parcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8, "Express")
    p2 = models.make_parcel("VPS1006", "Thendral Books", "Pudukkottai", 1, " EXPRESS ")
    p3 = models.make_parcel("VPS1003", "Arul Pharma", "Karur", 12, "fragile")
    assert isinstance(p1, models.ExpressParcel)
    assert p1.charge() == 90
    assert isinstance(p2, models.ExpressParcel)
    assert isinstance(p3, models.FragileParcel)
    assert isinstance(p3, models.StandardParcel)
    assert p3.charge() == 305

    with pytest.raises(ValueError, match="Unknown service: overnight"):
        models.make_parcel("VPS1009", "Arul Pharma", "Ariyalur", 3, "overnight")


def test_hub_operations_revenue_and_iteration():
    hub = models.Hub("Tiruchirappalli")
    p1 = models.make_parcel("VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard")
    p2 = models.make_parcel("VPS1002", "Kaveri Textiles", "Thanjavur", 0.8, "Express")
    p3 = models.make_parcel("VPS1003", "Arul Pharma", "Karur", 12, "fragile")
    p4 = models.make_parcel("VPS1004", "Meenakshi Sweets", "Madurai", 1.5, "standard")

    hub.add(p1)
    hub.add(p2)
    hub.add(p3)
    assert len(hub) == 3
    assert hub.total_revenue() == 495
    assert hub.find("VPS9999") is None
    assert hub.find("VPS1002") is p2

    with pytest.raises(ValueError, match="Duplicate parcel id: VPS1002"):
        hub.add(models.make_parcel("VPS1002", "Dup", "Madurai", 1, "standard"))

    hub.find("VPS1002").advance()
    hub.find("VPS1002").mark_returned()
    assert hub.total_revenue() == 405
    assert hub.count_by_status() == {"BOOKED": 2, "RETURNED": 1}

    hub.add(p4)
    assert [p.parcel_id for p in hub] == ["VPS1001", "VPS1002", "VPS1003", "VPS1004"]
    assert [p.parcel_id for p in hub.parcels_for("Madurai")] == ["VPS1001", "VPS1004"]
