from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import date, datetime
from typing import List, Optional


class Room(ABC):
    """Abstract base class for hotel rooms."""

    def __init__(self, room_number: str, price_per_night: float, capacity: int) -> None:
        self._room_number = room_number
        self._price_per_night = price_per_night
        self._capacity = capacity
        self._is_reserved = False

    @property
    def room_number(self) -> str:
        return self._room_number

    @property
    def price_per_night(self) -> float:
        return self._price_per_night

    @property
    def capacity(self) -> int:
        return self._capacity

    @property
    def is_reserved(self) -> bool:
        return self._is_reserved

    def reserve(self) -> None:
        self._is_reserved = True

    def release(self) -> None:
        self._is_reserved = False

    @abstractmethod
    def room_type(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def calculate_total_price(self, nights: int) -> float:
        raise NotImplementedError

    def to_dict(self) -> dict:
        return {
            "type": self.room_type(),
            "room_number": self.room_number,
            "price_per_night": self.price_per_night,
            "capacity": self.capacity,
            "is_reserved": self.is_reserved,
        }


class SingleRoom(Room):
    def __init__(self, room_number: str, price_per_night: float) -> None:
        super().__init__(room_number=room_number, price_per_night=price_per_night, capacity=1)

    def room_type(self) -> str:
        return "SingleRoom"

    def calculate_total_price(self, nights: int) -> float:
        return self.price_per_night * nights


class DoubleRoom(Room):
    def __init__(self, room_number: str, price_per_night: float) -> None:
        super().__init__(room_number=room_number, price_per_night=price_per_night, capacity=2)

    def room_type(self) -> str:
        return "DoubleRoom"

    def calculate_total_price(self, nights: int) -> float:
        discount = 0.95 if nights >= 3 else 1.0
        return self.price_per_night * nights * discount


class SuiteRoom(Room):
    def __init__(self, room_number: str, price_per_night: float, has_jacuzzi: bool = True) -> None:
        super().__init__(room_number=room_number, price_per_night=price_per_night, capacity=4)
        self._has_jacuzzi = has_jacuzzi

    @property
    def has_jacuzzi(self) -> bool:
        return self._has_jacuzzi

    def room_type(self) -> str:
        return "SuiteRoom"

    def calculate_total_price(self, nights: int) -> float:
        service_fee = 40.0
        return (self.price_per_night * nights) + service_fee

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["has_jacuzzi"] = self.has_jacuzzi
        return data


class Guest:
    def __init__(self, guest_id: str, full_name: str, email: str) -> None:
        self._guest_id = guest_id
        self._full_name = full_name
        self._email = email
        self._reservation_ids: List[str] = []

    @property
    def guest_id(self) -> str:
        return self._guest_id

    @property
    def full_name(self) -> str:
        return self._full_name

    @property
    def email(self) -> str:
        return self._email

    @property
    def reservation_ids(self) -> List[str]:
        return list(self._reservation_ids)

    def add_reservation(self, reservation_id: str) -> None:
        if reservation_id not in self._reservation_ids:
            self._reservation_ids.append(reservation_id)

    def remove_reservation(self, reservation_id: str) -> None:
        if reservation_id in self._reservation_ids:
            self._reservation_ids.remove(reservation_id)

    def to_dict(self) -> dict:
        return {
            "guest_id": self.guest_id,
            "full_name": self.full_name,
            "email": self.email,
            "reservation_ids": self.reservation_ids,
        }


class Reservation:
    def __init__(
        self,
        reservation_id: str,
        room_number: str,
        guest_id: str,
        check_in: date,
        check_out: date,
        created_at: Optional[datetime] = None,
        cancelled_at: Optional[datetime] = None,
    ) -> None:
        if check_out <= check_in:
            raise ValueError("Check-out date must be later than check-in date.")

        self._reservation_id = reservation_id
        self._room_number = room_number
        self._guest_id = guest_id
        self._check_in = check_in
        self._check_out = check_out
        self._created_at = created_at or datetime.now()
        self._cancelled_at = cancelled_at

    @property
    def reservation_id(self) -> str:
        return self._reservation_id

    @property
    def room_number(self) -> str:
        return self._room_number

    @property
    def guest_id(self) -> str:
        return self._guest_id

    @property
    def check_in(self) -> date:
        return self._check_in

    @property
    def check_out(self) -> date:
        return self._check_out

    @property
    def created_at(self) -> datetime:
        return self._created_at

    @property
    def cancelled_at(self) -> Optional[datetime]:
        return self._cancelled_at

    def nights(self) -> int:
        return (self.check_out - self.check_in).days

    def is_active(self) -> bool:
        return self.cancelled_at is None

    def cancel(self) -> None:
        self._cancelled_at = datetime.now()

    def to_dict(self) -> dict:
        return {
            "reservation_id": self.reservation_id,
            "room_number": self.room_number,
            "guest_id": self.guest_id,
            "check_in": self.check_in.isoformat(),
            "check_out": self.check_out.isoformat(),
            "created_at": self.created_at.isoformat(),
            "cancelled_at": self.cancelled_at.isoformat() if self.cancelled_at else None,
        }
