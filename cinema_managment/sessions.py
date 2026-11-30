"""Работа с сеансами."""

sessions = []
_next_id = 1


def add_session(movie_id, hall_id, date_time, price):
    global _next_id
    session = {
        "id": _next_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date_time": date_time,
        "price": price,
    }
    sessions.append(session)
    _next_id += 1
    return session


def get_session(session_id):
    for session in sessions:
        if session["id"] == session_id:
            return session
    return None


def show_sessions():
    if not sessions:
        print("Сеансов пока нет.")
        return
    for session in sessions:
        print(
            f'Сеанс {session["id"]}: фильм №{session["movie_id"]}, '
            f'зал №{session["hall_id"]}, {session["date_time"]}, '
            f'{session["price"]} сом'
        )
