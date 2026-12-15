# models.py - Parcel class hierarchy and Hub for Vaigai Parcel Service
import math
import re


class InvalidStatusError(Exception):
    """Raised when an invalid parcel status transition is attempted."""


# AI-assisted (Gemini) - pending student review
class Parcel:
    """Base class for Vaigai Parcel Service parcels."""

    service = "parcel"
    _NEXT_STATUS = {
        "BOOKED": "IN_TRANSIT",
        "IN_TRANSIT": "OUT_FOR_DELIVERY",
        "OUT_FOR_DELIVERY": "DELIVERED",
    }
    _RETURNABLE_STATUSES = {"IN_TRANSIT", "OUT_FOR_DELIVERY"}

    def __init__(self, parcel_id, sender, destination, weight_kg):
        if not isinstance(parcel_id, str) or not re.fullmatch(r"VPS[0-9]{4}", parcel_id):
            raise ValueError(f"Invalid parcel id: {parcel_id}")
        if not isinstance(sender, str) or not sender.strip():
            raise ValueError("Sender must not be empty")
        if not isinstance(destination, str) or not destination.strip():
            raise ValueError("Destination must not be empty")
        if isinstance(weight_kg, bool) or not isinstance(weight_kg, (int, float)):
            raise ValueError("Weight must be a number")
        if not math.isfinite(weight_kg) or weight_kg <= 0 or weight_kg > 30:
            raise ValueError("Weight must be > 0 and at most 30 kg")

        self.parcel_id = parcel_id
        self.sender = sender.strip()
        self.destination = destination.strip()
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]

    def billable_kg(self):
        """Return weight rounded up to the next whole kg, minimum 1 kg."""
        return max(1, math.ceil(self.weight_kg))

    def charge(self):
        """Return delivery charge in rupees (implemented by subclasses)."""
        raise NotImplementedError("Subclasses must implement charge()")

    def advance(self):
        """Advance parcel to the next delivery stage."""
        if self.status not in self._NEXT_STATUS:
            raise InvalidStatusError(f"Cannot advance parcel from {self.status}")
        self.status = self._NEXT_STATUS[self.status]
        self.history.append(self.status)

    def mark_returned(self):
        """Mark parcel as RETURNED if in transit or out for delivery."""
        if self.status not in self._RETURNABLE_STATUSES:
            raise InvalidStatusError(f"Cannot return parcel from {self.status}")
        self.status = "RETURNED"
        self.history.append("RETURNED")

    def to_dict(self):
        """Return a serializable dictionary representation of the parcel."""
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge(),
        }

    def __repr__(self):
        return (
            f"{self.__class__.__name__}({self.parcel_id!r}, "
            f"{self.destination!r}, {self.weight_kg} kg, {self.status})"
        )


# AI-assisted (Gemini) - pending student review
class StandardParcel(Parcel):
    """Standard parcel charged Rs 40 base plus Rs 20 per billable kg."""

    service = "standard"

    def charge(self):
        """Return standard delivery charge in rupees."""
        return 40 + 20 * self.billable_kg()


class ExpressParcel(Parcel):
    """Express parcel charged Rs 60 base plus Rs 30 per billable kg."""

    service = "express"

    def charge(self):
        """Return express delivery charge in rupees."""
        return 60 + 30 * self.billable_kg()


class FragileParcel(StandardParcel):
    """Fragile parcel charged standard rate plus Rs 25 handling."""

    service = "fragile"

    def charge(self):
        """Return fragile delivery charge using StandardParcel.charge()."""
        return super().charge() + 25
