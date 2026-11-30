"""Работа с кинозалами."""

halls = []
_next_id = 1


def add_hall(name, seats):
    global _next_id
    hall = {"id": _next_id, "name": name, "seats": seats}
    halls.append(hall)
    _next_id += 1
    return hall


def get_hall(hall_id):
    for hall in halls:
        if hall["id"] == hall_id:
            return hall
    return None


def show_halls():
    if not halls:
        print("Кинозалов пока нет.")
        return
    for hall in halls:
        print(f'{hall["id"]}. {hall["name"]} — мест: {hall["seats"]}')
