from datetime import date

from hotel_system.models import DoubleRoom, Guest, SingleRoom, SuiteRoom
from hotel_system.storage import JsonStorage
from hotel_system.system import Hotel


def print_rooms(hotel: Hotel) -> None:
    print(f"\nRooms in {hotel.name}:")
    for room in hotel.rooms.values():
        print(
            f"- {room.room_number}: {room.room_type()} | "
            f"Price: {room.price_per_night} | Reserved: {room.is_reserved}"
        )


def main() -> None:
    storage = JsonStorage("data/hotel_data.json")
    hotel = Hotel("Sunrise Hotel", storage)

    hotel.add_room(SingleRoom("101", 60.0))
    hotel.add_room(DoubleRoom("202", 95.0))
    hotel.add_room(SuiteRoom("303", 180.0, has_jacuzzi=True))

    hotel.add_guest(Guest("G001", "Alice Brown", "alice@example.com"))
    hotel.add_guest(Guest("G002", "Bob Miller", "bob@example.com"))

    print_rooms(hotel)

    reservation = hotel.make_reservation(
        reservation_id="R001",
        room_number="202",
        guest_id="G001",
        check_in=date(2026, 5, 1),
        check_out=date(2026, 5, 5),
    )
    total = hotel.calculate_bill("R001")

    print(
        f"\nReservation created: {reservation.reservation_id}, "
        f"guest {reservation.guest_id}, room {reservation.room_number}"
    )
    print(f"Total bill: {total:.2f}")

    hotel.save_to_file()
    print("\nData saved to file.")

    loaded_hotel = Hotel("Loaded Hotel", storage)
    loaded_hotel.load_from_file()
    print("Loaded data from file successfully.")
    print_rooms(loaded_hotel)


if __name__ == "__main__":
    main()
