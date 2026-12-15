# Vaigai Parcel Service (VPS)

JRBA Section 2 – Software Programmer Practical Assessment (`jrba-programmer-urk23ai1013`).

A Python command-line application for Vaigai Parcel Service (Tiruchirappalli hub) that validates daily parcel bookings, calculates parcel charges and monthly business invoices, plans shortest van routes across central Tamil Nadu towns, and exports structured reports.

## Requirements

- **Python 3.10 or newer** (standard library only, plus `pytest` for automated testing)

## Installation & Virtual Environment Setup

```bash
git clone https://github.com/Chandru030206/jrba-programmer-urk23ai1013.git
cd jrba-programmer-urk23ai1013
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## CLI Commands (`vps.py`)

Run all commands from the top-level repository folder:

| Command | What it does | Exit codes |
| --- | --- | --- |
| `python vps.py summary <bookings.csv>` | Reads a messy bookings CSV, skips blank lines, rejects invalid rows with physical line numbers, and prints valid count, rejected count, total charge, and service breakdown (sorted A–Z). | `0` on success; `1` if the file is missing |
| `python vps.py export <bookings.csv> <output.json>` | Writes a JSON report containing `valid_count`, `rejected`, `total_charge`, and `parcels` (creating missing output directories automatically). | `0` on success; `1` if the file is missing |
| `python vps.py route <from> <to> [--roads <file>]` | Computes the shortest route between two towns using Dijkstra's algorithm on `data/roads.csv` (or a custom `--roads` CSV). | `0` on route found or no route; `1` on unknown town or missing roads file |

### Example Runs

```bash
python vps.py summary data/bookings.csv
python vps.py export data/bookings.csv out/report.json
python vps.py route Tiruchirappalli Madurai
python vps.py route Tiruchirappalli Rameswaram
```

## Running Tests and Benchmarks

```bash
python -m pytest -v
python bench.py
```
