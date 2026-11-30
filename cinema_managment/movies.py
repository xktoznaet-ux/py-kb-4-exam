"""Работа с фильмами."""

movies = []
_next_id = 1


def add_movie(title, duration, genre):
    global _next_id
    movie = {
        "id": _next_id,
        "title": title,
        "duration": duration,
        "genre": genre,
    }
    movies.append(movie)
    _next_id += 1
    return movie


def get_movie(movie_id):
    for movie in movies:
        if movie["id"] == movie_id:
            return movie
    return None


def show_movies():
    if not movies:
        print("Фильмов пока нет.")
        return
    for movie in movies:
        print(
            f'{movie["id"]}. {movie["title"]} — '
            f'{movie["duration"]} мин., жанр: {movie["genre"]}'
        )
