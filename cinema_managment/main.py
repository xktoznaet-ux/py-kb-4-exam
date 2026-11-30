"""Главное меню системы управления кинотеатром."""

from movies import add_movie, show_movies
from halss import add_hall, show_halls
from sessions import add_session, show_sessions, get_session
from bookings import book_seat, show_bookings


def read_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Введите число больше нуля.")
        except ValueError:
            print("Нужно ввести целое число.")


def main():
    while True:
        print("\n=== CINEMA MANAGEMENT ===")
        print("1. Добавить фильм")
        print("2. Показать фильмы")
        print("3. Добавить кинозал")
        print("4. Показать кинозалы")
        print("5. Добавить сеанс")
        print("6. Показать сеансы")
        print("7. Забронировать место")
        print("8. Показать бронирования")
        print("0. Выход")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            title = input("Название фильма: ").strip()
            duration = read_int("Длительность в минутах: ")
            genre = input("Жанр: ").strip()
            add_movie(title, duration, genre)
            print("Фильм добавлен.")

        elif choice == "2":
            show_movies()

        elif choice == "3":
            name = input("Название зала: ").strip()
            seats = read_int("Количество мест: ")
            add_hall(name, seats)
            print("Кинозал добавлен.")

        elif choice == "4":
            show_halls()

        elif choice == "5":
            movie_id = read_int("ID фильма: ")
            hall_id = read_int("ID зала: ")
            date_time = input("Дата и время (например, 30.11.2026 18:00): ").strip()
            price = read_int("Цена билета в сомах: ")
            add_session(movie_id, hall_id, date_time, price)
            print("Сеанс добавлен.")

        elif choice == "6":
            show_sessions()

        elif choice == "7":
            session_id = read_int("ID сеанса: ")
            session = get_session(session_id)
            if session is None:
                print("Сеанс с таким ID не найден.")
                continue
            customer = input("Имя клиента: ").strip()
            seat = read_int("Номер места: ")
            try:
                book_seat(session_id, customer, seat)
                print("Место успешно забронировано.")
            except ValueError as error:
                print(error)

        elif choice == "8":
            show_bookings()

        elif choice == "0":
            print("До свидания!")
            break

        else:
            print("Такого пункта нет. Попробуйте ещё раз.")


if __name__ == "__main__":
    main()
