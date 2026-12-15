# vps.py - Command-line tool for Vaigai Parcel Service
import argparse
import csv
import json
from pathlib import Path
import sys

import algorithms
import models


# AI-assisted (Gemini) - pending student review
def _parse_number(text):
    """Parse a numeric string into int when whole-number, otherwise float."""
    value = float(text)
    if value.is_integer() and "." not in text and "e" not in text.lower():
        return int(text)
    return value


# AI-assisted (Gemini) - pending student review
def load_bookings(path):
    """Load bookings CSV into a Hub and a list of rejected row dictionaries."""
    hub = models.Hub("Tiruchirappalli")
    rejected = []

    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        prev_line_num = 0
        header_seen = False
        for row in reader:
            line_num = prev_line_num + 1
            prev_line_num = reader.line_num
            if not header_seen:
                header_seen = True
                continue
            if not row or all(cell.strip() == "" for cell in row):
                continue

            fields = [cell.strip() for cell in row]
            if len(fields) != 5:
                rejected.append(
                    {"line": line_num, "reason": f"Expected 5 columns, got {len(fields)}"}
                )
                continue

            parcel_id, sender, destination, weight_text, service = fields
            try:
                weight_kg = _parse_number(weight_text)
                parcel = models.make_parcel(parcel_id, sender, destination, weight_kg, service)
                hub.add(parcel)
            except ValueError as exc:
                rejected.append({"line": line_num, "reason": str(exc)})

    return hub, rejected


# AI-assisted (Gemini) - pending student review
def _cmd_summary(bookings_path):
    """Print booking summary lines for the given CSV path."""
    hub, rejected = load_bookings(bookings_path)
    service_counts = {}
    for parcel in hub:
        service_counts[parcel.service] = service_counts.get(parcel.service, 0) + 1

    service_parts = ", ".join(
        f"{service}={service_counts[service]}" for service in sorted(service_counts)
    )
    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print(f"By service: {service_parts}")
    return 0


# AI-assisted (Gemini) - pending student review
def _cmd_export(bookings_path, output_path):
    """Export valid parcels and rejected rows to JSON."""
    hub, rejected = load_bookings(bookings_path)
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub],
    }
    with open(destination, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)
    print(f"Wrote {output_path} ({len(hub)} parcels)")
    return 0


# AI-assisted (Gemini) - pending student review
def _cmd_route(origin, destination, roads_path):
    """Find and print the shortest route between two towns."""
    with open(roads_path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = [
            (row["from"].strip(), row["to"].strip(), _parse_number(row["km"].strip()))
            for row in reader
        ]

    graph = algorithms.build_graph(rows)
    total_km, path = algorithms.shortest_route(graph, origin, destination)
    if total_km is None:
        print(f"No route from {origin} to {destination}")
    else:
        print(f"{' -> '.join(path)} ({total_km} km)")
    return 0


def _build_parser():
    """Build the CLI argument parser for vps.py."""
    parser = argparse.ArgumentParser(description="Vaigai Parcel Service CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    summary_parser = subparsers.add_parser("summary", help="Summarize a bookings CSV")
    summary_parser.add_argument("bookings", help="Path to bookings CSV file")

    export_parser = subparsers.add_parser("export", help="Export bookings to JSON")
    export_parser.add_argument("bookings", help="Path to bookings CSV file")
    export_parser.add_argument("output", help="Path to output JSON file")

    route_parser = subparsers.add_parser("route", help="Find shortest route between two towns")
    route_parser.add_argument("origin", help="Starting town name")
    route_parser.add_argument("destination", help="Destination town name")
    route_parser.add_argument(
        "--roads",
        default="data/roads.csv",
        help="Path to roads CSV file (default: data/roads.csv)",
    )

    return parser


def main(argv=None):
    """Run the VPS CLI and return a process exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "summary":
            return _cmd_summary(args.bookings)
        if args.command == "export":
            return _cmd_export(args.bookings, args.output)
        if args.command == "route":
            return _cmd_route(args.origin, args.destination, args.roads)
    except FileNotFoundError as exc:
        missing = exc.filename or getattr(args, "bookings", "") or getattr(args, "roads", "")
        print(f"Error: file not found: {missing}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 1


if __name__ == "__main__":
    sys.exit(main())
