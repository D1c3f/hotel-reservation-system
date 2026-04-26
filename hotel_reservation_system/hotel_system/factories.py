from __future__ import annotations

from hotel_system.models import DoubleRoom, Room, SingleRoom, SuiteRoom


class RoomFactory:
    """Factory Method for room creation."""

    @staticmethod
    def create_room(data: dict) -> Room:
        room_type = data["type"]

        if room_type == "SingleRoom":
            room = SingleRoom(
                room_number=data["room_number"],
                price_per_night=float(data["price_per_night"]),
            )
        elif room_type == "DoubleRoom":
            room = DoubleRoom(
                room_number=data["room_number"],
                price_per_night=float(data["price_per_night"]),
            )
        elif room_type == "SuiteRoom":
            room = SuiteRoom(
                room_number=data["room_number"],
                price_per_night=float(data["price_per_night"]),
                has_jacuzzi=bool(data.get("has_jacuzzi", True)),
            )
        else:
            raise ValueError(f"Unsupported room type: {room_type}")

        if data.get("is_reserved", False):
            room.reserve()

        return room
