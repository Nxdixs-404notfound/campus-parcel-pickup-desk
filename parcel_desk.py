"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""

from parcel import Parcel


class ParcelDesk:
    def __init__(self):
        self._parcels: dict[str, Parcel] = {}
        self._history: list[str] = []

    def register(self, tracking_id: str, owner: str) -> Parcel:
        parcel = Parcel(tracking_id, owner)
        if parcel.tracking_id in self._parcels:
            raise ValueError(f"Duplicate tracking ID: {parcel.tracking_id}")
        self._parcels[parcel.tracking_id] = parcel
        return parcel

    def find(self, tracking_id: str) -> Parcel:
        key = tracking_id.strip() if isinstance(tracking_id, str) else tracking_id
        if key not in self._parcels:
            raise KeyError(f"Unknown tracking ID: {tracking_id}")
        return self._parcels[key]

    def pending_for(self, owner: str) -> list[str]:
        target_owner = owner.strip() if isinstance(owner, str) else owner
        return sorted(
            parcel.tracking_id
            for parcel in self._parcels.values()
            if not parcel.collected and parcel.owner == target_owner
        )

    def pickup(self, tracking_id: str, owner: str) -> str:
        parcel = self.find(tracking_id)
        target_owner = owner.strip() if isinstance(owner, str) else owner
        if not isinstance(target_owner, str) or parcel.owner != target_owner:
            raise ValueError("Parcel belongs to a different owner")
        parcel.mark_collected()
        receipt = f"Receipt #{len(self._history) + 1}: {parcel.tracking_id} ({parcel.owner})"
        self._history.append(receipt)
        return receipt

    def history(self) -> list[str]:
        return list(self._history)

    def __len__(self) -> int:
        return sum(1 for parcel in self._parcels.values() if not parcel.collected)
