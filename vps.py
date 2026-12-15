# vps.py - Command-line tool for Vaigai Parcel Service
import csv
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
        for line_num, row in enumerate(reader, start=1):
            if line_num == 1:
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
