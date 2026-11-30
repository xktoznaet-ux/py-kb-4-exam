"""Бронирование мест."""

bookings = []
_next_id = 1


def book_seat(session_id, customer_name, seat_number):
    global _next_id
    for booking in bookings:
        if (
            booking["session_id"] == session_id
            and booking["seat_number"] == seat_number
        ):
            raise ValueError("Это место уже забронировано.")

    booking = {
        "id": _next_id,
        "session_id": session_id,
        "customer_name": customer_name,
        "seat_number": seat_number,
    }
    bookings.append(booking)
    _next_id += 1
    return booking


def show_bookings():
    if not bookings:
        print("Бронирований пока нет.")
        return
    for booking in bookings:
        print(
            f'Бронь {booking["id"]}: {booking["customer_name"]}, '
            f'сеанс №{booking["session_id"]}, '
            f'место {booking["seat_number"]}'
        )
