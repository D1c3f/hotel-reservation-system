from __future__ import annotations

from datetime import date, datetime
from typing import Dict, List

from hotel_system.factories import RoomFactory
from hotel_system.models import Guest, Reservation, Room
from hotel_system.storage import JsonStorage


class Hotel:
    def __init__(self, name: str, storage: JsonStorage) -> None:
        self._name = name
        self._storage = storage
        self._rooms: Dict[str, Room] = {}
        self._guests: Dict[str, Guest] = {}
        self._reservations: Dict[str, Reservation] = {}

    @property
    def name(self) -> str:
        return self._name

    @property
    def rooms(self) -> Dict[str, Room]:
        return self._rooms

    @property
    def guests(self) -> Dict[str, Guest]:
        return self._guests

    @property
    def reservations(self) -> Dict[str, Reservation]:
        return self._reservations

    def add_room(self, room: Room) -> None:
        if room.room_number in self._rooms:
            raise ValueError("Room with this number already exists.")
        self._rooms[room.room_number] = room

    def add_guest(self, guest: Guest) -> None:
        if guest.guest_id in self._guests:
            raise ValueError("Guest with this ID already exists.")
        self._guests[guest.guest_id] = guest

    def list_available_rooms(self) -> List[Room]:
        return [room for room in self._rooms.values() if not room.is_reserved]

    def find_room(self, room_number: str) -> Room:
        if room_number not in self._rooms:
            raise ValueError("Room not found.")
        return self._rooms[room_number]

    def find_guest(self, guest_id: str) -> Guest:
        if guest_id not in self._guests:
            raise ValueError("Guest not found.")
        return self._guests[guest_id]

    def make_reservation(
        self,
        reservation_id: str,
        room_number: str,
        guest_id: str,
        check_in: date,
        check_out: date,
    ) -> Reservation:
        room = self.find_room(room_number)
        guest = self.find_guest(guest_id)

        if room.is_reserved:
            raise ValueError("Room is already reserved.")

        reservation = Reservation(
            reservation_id=reservation_id,
            room_number=room_number,
            guest_id=guest_id,
            check_in=check_in,
            check_out=check_out,
        )

        self._reservations[reservation.reservation_id] = reservation
        room.reserve()
        guest.add_reservation(reservation.reservation_id)
        return reservation

    def cancel_reservation(self, reservation_id: str) -> None:
        if reservation_id not in self._reservations:
            raise ValueError("Reservation not found.")

        reservation = self._reservations[reservation_id]
        if not reservation.is_active():
            raise ValueError("Reservation is already cancelled.")

        room = self.find_room(reservation.room_number)
        guest = self.find_guest(reservation.guest_id)

        reservation.cancel()
        room.release()
        guest.remove_reservation(reservation_id)

    def calculate_bill(self, reservation_id: str) -> float:
        if reservation_id not in self._reservations:
            raise ValueError("Reservation not found.")

        reservation = self._reservations[reservation_id]
        room = self.find_room(reservation.room_number)
        return room.calculate_total_price(reservation.nights())

    def save_to_file(self) -> None:
        data = {
            "hotel_name": self.name,
            "rooms": [room.to_dict() for room in self._rooms.values()],
            "guests": [guest.to_dict() for guest in self._guests.values()],
            "reservations": [reservation.to_dict() for reservation in self._reservations.values()],
        }
        self._storage.save(data)

    def load_from_file(self) -> None:
        data = self._storage.load()
        self._rooms.clear()
        self._guests.clear()
        self._reservations.clear()

        for room_data in data.get("rooms", []):
            room = RoomFactory.create_room(room_data)
            self._rooms[room.room_number] = room

        for guest_data in data.get("guests", []):
            guest = Guest(
                guest_id=guest_data["guest_id"],
                full_name=guest_data["full_name"],
                email=guest_data["email"],
            )
            for reservation_id in guest_data.get("reservation_ids", []):
                guest.add_reservation(reservation_id)
            self._guests[guest.guest_id] = guest

        for reservation_data in data.get("reservations", []):
            reservation = Reservation(
                reservation_id=reservation_data["reservation_id"],
                room_number=reservation_data["room_number"],
                guest_id=reservation_data["guest_id"],
                check_in=date.fromisoformat(reservation_data["check_in"]),
                check_out=date.fromisoformat(reservation_data["check_out"]),
                created_at=datetime.fromisoformat(reservation_data["created_at"]),
                cancelled_at=(
                    datetime.fromisoformat(reservation_data["cancelled_at"])
                    if reservation_data["cancelled_at"]
                    else None
                ),
            )
            self._reservations[reservation.reservation_id] = reservation
